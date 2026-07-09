#!/usr/bin/env pwsh
# =============================================================================
# deploy.ps1 — Script de Deploy Sênior | Trilha dos Juros
# =============================================================================
# Uso: .\deploy.ps1 "descricao do que foi alterado"
# =============================================================================

param(
    [Parameter(Mandatory=$false)]
    [string]$Mensagem = ""
)

# ---------------------------------------------------------------------------
# Configuração
# ---------------------------------------------------------------------------
$GIT_ROOT   = "c:\Users\ericm\OneDrive\Área de Trabalho\PESSOAL\RH CVs\Trilha dos Juros"
$PROJ_DIR   = "3_Front_End"
$BRANCH     = "main"

# Arquivos que NUNCA devem subir (gerados automaticamente pelo sistema)
$IGNORAR    = @(
    "../out_editorial.json",
    "../out_radar.json"
)

# Cores para o terminal
function Write-Step  { param($t) Write-Host "`n🔷 $t" -ForegroundColor Cyan }
function Write-OK    { param($t) Write-Host "   ✅ $t" -ForegroundColor Green }
function Write-Warn  { param($t) Write-Host "   ⚠️  $t" -ForegroundColor Yellow }
function Write-Fail  { param($t) Write-Host "`n   ❌ ERRO: $t" -ForegroundColor Red }

function Abort {
    param($motivo)
    Write-Fail $motivo
    Write-Host "`n🚫 Deploy cancelado. Nenhuma alteração foi enviada.`n" -ForegroundColor Red
    exit 1
}

# ---------------------------------------------------------------------------
# Banner
# ---------------------------------------------------------------------------
Write-Host ""
Write-Host "╔══════════════════════════════════════════════════╗" -ForegroundColor DarkCyan
Write-Host "║     🚀  TRILHA DOS JUROS — DEPLOY SÊNIOR         ║" -ForegroundColor DarkCyan
Write-Host "╚══════════════════════════════════════════════════╝" -ForegroundColor DarkCyan

# ---------------------------------------------------------------------------
# PASSO 0 — Mensagem de commit
# ---------------------------------------------------------------------------
if (-not $Mensagem -or $Mensagem.Trim() -eq "") {
    $Mensagem = Read-Host "`n📝 Descreva o que foi alterado neste deploy"
}
if (-not $Mensagem -or $Mensagem.Trim() -eq "") {
    Abort "Uma mensagem de commit é obrigatória."
}

# ---------------------------------------------------------------------------
# PASSO 1 — Verificar se o Git está disponível
# ---------------------------------------------------------------------------
Write-Step "Verificando ambiente Git..."
try {
    $gitVersion = git --version 2>&1
    Write-OK "Git encontrado: $gitVersion"
} catch {
    Abort "Git não encontrado. Instale o Git e tente novamente."
}

# ---------------------------------------------------------------------------
# PASSO 2 — Ir para a raiz do repositório
# ---------------------------------------------------------------------------
Write-Step "Navegando para a raiz do repositório..."
Set-Location $GIT_ROOT
if ($LASTEXITCODE -ne 0 -and -not (Test-Path $GIT_ROOT)) {
    Abort "Pasta do projeto não encontrada: $GIT_ROOT"
}
Write-OK "Localização: $GIT_ROOT"

# ---------------------------------------------------------------------------
# PASSO 3 — Verificar branch atual
# ---------------------------------------------------------------------------
Write-Step "Verificando branch..."
$branchAtual = git rev-parse --abbrev-ref HEAD 2>&1
if ($branchAtual -ne $BRANCH) {
    Abort "Você está na branch '$branchAtual'. O deploy só é permitido na branch '$BRANCH'."
}
Write-OK "Branch: $branchAtual ✓"

# ---------------------------------------------------------------------------
# PASSO 4 — Buscar atualizações do GitHub (sem aplicar ainda)
# ---------------------------------------------------------------------------
Write-Step "Buscando atualizações do GitHub (git fetch)..."
git fetch origin $BRANCH 2>&1 | Out-Null
if ($LASTEXITCODE -ne 0) {
    Write-Warn "Não foi possível conectar ao GitHub. Verifique sua internet."
    Write-Warn "Continuando com o estado local..."
} else {
    Write-OK "Fetch concluído."
}

# ---------------------------------------------------------------------------
# PASSO 5 — Verificar se há commits no remoto que não temos
# ---------------------------------------------------------------------------
Write-Step "Verificando divergência entre local e remoto..."
$behind = git rev-list HEAD..origin/$BRANCH --count 2>&1
if ($behind -gt 0) {
    Write-Warn "O GitHub tem $behind commit(s) que você não tem localmente."
    Write-Step "Integrando commits do GitHub via MERGE (seguro)..."
    git merge origin/$BRANCH --no-edit 2>&1
    if ($LASTEXITCODE -ne 0) {
        Abort "Conflito de merge detectado. Resolva manualmente e tente novamente."
    }
    Write-OK "Merge concluído. Histórico preservado."
} else {
    Write-OK "Repositório local está atualizado."
}

# ---------------------------------------------------------------------------
# PASSO 6 — Verificar se há algo para commitar no projeto
# ---------------------------------------------------------------------------
Write-Step "Verificando arquivos alterados em '$PROJ_DIR'..."
$statusSaida = git status --porcelain $PROJ_DIR 2>&1
$arquivosAlterados = $statusSaida | Where-Object { $_ -match "^\s*[MADRCU?]" }

if (-not $arquivosAlterados) {
    Write-Warn "Nenhuma alteração detectada em '$PROJ_DIR'."
    Write-Host "`n💡 O site já está atualizado na Vercel. Nada a fazer.`n" -ForegroundColor Yellow
    exit 0
}

Write-OK "Arquivos alterados encontrados:"
$arquivosAlterados | ForEach-Object { Write-Host "      $_" -ForegroundColor Gray }

# ---------------------------------------------------------------------------
# PASSO 7 — Staging (apenas os arquivos do projeto, excluindo os ignorados)
# ---------------------------------------------------------------------------
Write-Step "Adicionando arquivos ao commit (git add)..."
git add $PROJ_DIR 2>&1 | Out-Null

# Remove os arquivos que não devem subir
foreach ($arq in $IGNORAR) {
    $fullPath = Join-Path $PROJ_DIR $arq
    git reset HEAD $arq 2>&1 | Out-Null
}

Write-OK "Arquivos preparados para o commit."

# ---------------------------------------------------------------------------
# PASSO 8 — Verificar se o staging tem algo depois da limpeza
# ---------------------------------------------------------------------------
$stagedFiles = git diff --cached --name-only 2>&1
if (-not $stagedFiles) {
    Write-Warn "Após excluir arquivos automáticos, não sobrou nada para commitar."
    git reset HEAD 2>&1 | Out-Null
    Write-Host "`n💡 Nenhum deploy necessário.`n" -ForegroundColor Yellow
    exit 0
}

# ---------------------------------------------------------------------------
# PASSO 9 — Commit com mensagem padronizada
# ---------------------------------------------------------------------------
Write-Step "Criando commit..."
$msgFinal = "deploy: $Mensagem"
git commit -m $msgFinal 2>&1
if ($LASTEXITCODE -ne 0) {
    Abort "Falha ao criar o commit. Verifique as mensagens acima."
}
Write-OK "Commit criado: '$msgFinal'"

# ---------------------------------------------------------------------------
# PASSO 10 — Push para o GitHub (que dispara a Vercel automaticamente)
# ---------------------------------------------------------------------------
Write-Step "Enviando para o GitHub e disparando deploy na Vercel..."
git push origin $BRANCH 2>&1
if ($LASTEXITCODE -ne 0) {
    Abort "Push falhou. Verifique sua conexão ou permissões do repositório."
}

# ---------------------------------------------------------------------------
# Sucesso!
# ---------------------------------------------------------------------------
$commitHash = git rev-parse --short HEAD 2>&1
Write-Host ""
Write-Host "╔══════════════════════════════════════════════════╗" -ForegroundColor Green
Write-Host "║   ✅  DEPLOY CONCLUÍDO COM SUCESSO!              ║" -ForegroundColor Green
Write-Host "╚══════════════════════════════════════════════════╝" -ForegroundColor Green
Write-Host ""
Write-Host "   📦 Commit : $commitHash" -ForegroundColor White
Write-Host "   💬 Msg    : $msgFinal"   -ForegroundColor White
Write-Host "   🌍 URL    : https://trilhadosjuros.com.br"       -ForegroundColor White
Write-Host "   🔗 Vercel : https://vercel.com/ericmacedos/trilha-dos-juros" -ForegroundColor White
Write-Host ""
Write-Host "   ⏱️  A Vercel estará no ar em aproximadamente 60 segundos." -ForegroundColor DarkGray
Write-Host ""
