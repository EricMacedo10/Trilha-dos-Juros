param([switch]$DryRun)

$REGION      = "us-east-1"
$ROOT_DIR    = Split-Path -Parent $MyInvocation.MyCommand.Path
$LAMBDAS_DIR = Join-Path $ROOT_DIR "5_AWS_Cloud\lambdas"
$BUILD_DIR   = Join-Path $ROOT_DIR "5_AWS_Cloud\.build"

$LAMBDA_MAP = @{
    "api_handler"       = "api_handler"
    "radar_runner"      = "radar_runner"
    "editorial_runner"  = "editorial_runner"
    "market_updater"    = "market_updater"
    "commodity_scraper" = "commodity_scraper"
}

Write-Host "--- Trilha dos Juros: Lambda Deploy ---" -ForegroundColor Cyan

if (Test-Path $BUILD_DIR) { Remove-Item -Recurse -Force $BUILD_DIR }
New-Item -ItemType Directory -Path $BUILD_DIR | Out-Null

foreach ($lf in $LAMBDA_MAP.Keys) {
    $fn  = $LAMBDA_MAP[$lf]
    $src = Join-Path $LAMBDAS_DIR $lf
    $pkg = Join-Path $BUILD_DIR $lf
    $req = Join-Path $src "requirements.txt"
    $zip = Join-Path $BUILD_DIR ($lf + ".zip")

    Write-Host ("[BUILD] " + $lf + " -> " + $fn) -ForegroundColor Yellow
    New-Item -ItemType Directory -Path $pkg | Out-Null
    Copy-Item (Join-Path $src "lambda_function.py") -Destination $pkg

    if (Test-Path $req) {
        $rlines = Get-Content $req | Where-Object { $_ -notmatch "^#" -and $_.Trim() -ne "" }
        if ($rlines) {
            Write-Host "  Installing deps for Amazon Linux 2..." -ForegroundColor Gray
            pip install --platform manylinux2014_x86_64 --target $pkg --implementation cp --python-version 3.11 --only-binary=:all: --upgrade -r $req --quiet
            if ($LASTEXITCODE -ne 0) {
                Write-Host "  Fallback: standard install..." -ForegroundColor DarkYellow
                pip install --target $pkg -r $req --quiet
            }
            Write-Host "  Deps OK." -ForegroundColor Green
        }
    }

    Compress-Archive -Path (Join-Path $pkg "*") -DestinationPath $zip -Force
    $kb = [math]::Round((Get-Item $zip).Length / 1KB, 1)
    Write-Host ("  ZIP: " + $kb + " KB") -ForegroundColor Gray

    if (-not $DryRun) {
        Write-Host ("  Uploading " + $fn + "...") -ForegroundColor Gray
        aws lambda update-function-code --function-name $fn --zip-file ("fileb://" + $zip) --region $REGION | Out-Null
        if ($LASTEXITCODE -eq 0) {
            Write-Host ("  [OK] " + $fn) -ForegroundColor Green
        } else {
            Write-Host ("  [FAIL] " + $fn) -ForegroundColor Red
        }
    } else {
        Write-Host "  [DRY-RUN] Skipping deploy." -ForegroundColor DarkYellow
    }
    Write-Host ""
}

Write-Host "--- Deploy complete ---" -ForegroundColor Cyan
