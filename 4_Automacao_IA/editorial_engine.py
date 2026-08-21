import os
import sys
import json
import argparse
import feedparser
import requests
from openai import OpenAI
import socket
import re
from datetime import datetime, timezone, timedelta
from dotenv import load_dotenv

# Fuso Horário BRT (Brasília)
BRT = timezone(timedelta(hours=-3))

# Constantes Temporais Globais (Anti-Alucinação)
DIAS_SEMANA = {
    'Monday': 'Segunda-feira', 'Tuesday': 'Terça-feira', 'Wednesday': 'Quarta-feira',
    'Thursday': 'Quinta-feira', 'Friday': 'Sexta-feira', 'Saturday': 'Sábado', 'Sunday': 'Domingo'
}

# Configuração de timeout global para evitar travamentos em feeds lentos
socket.setdefaulttimeout(10)

# Configurações do Ambiente
load_dotenv()

# Inicializa cliente DeepSeek (Provedor Único)
DEEPSEEK_KEY = os.getenv("DEEPSEEK_API_KEY")

deepseek_client = None
if DEEPSEEK_KEY:
    deepseek_client = OpenAI(api_key=DEEPSEEK_KEY, base_url="https://api.deepseek.com")
    print("-> DeepSeek configurado com sucesso.")
else:
    print("ERRO CRÍTICO: DEEPSEEK_API_KEY não encontrada! O motor editorial não funcionará.")


# Fontes de Notícias RSS (Foco em Portais Financeiros de Elite)
NEWS_SOURCES = {
    "Brasil_Investing": "https://br.investing.com/rss/market_overview.rss",
    "Brasil_Yahoo": "https://br.financas.yahoo.com/rss",
    "Global_Yahoo": "https://finance.yahoo.com/rss/topstories",
    "InfoMoney": "https://www.infomoney.com.br/feed/",
    "Valor_Economico": "https://valor.globo.com/rss/valor/",
    "MoneyTimes": "https://www.moneytimes.com.br/feed/",
    "InvestNews": "https://investnews.com.br/feed/",
    "Forbes_Brasil": "https://forbes.com.br/feed/",
    "Bloomberg_Linea": "https://www.bloomberglinea.com.br/arc/outboundfeeds/rss/?outputType=xml",
    "BMC_News": "https://bmcnews.com.br/feed/"
}

# Canais de Sabedoria Premium (Extract via Firecrawl)
PREMIUM_SOURCES = {
    "morning": "https://insights.agorainvestimentos.com.br/play/conteudo/92798536/arquivo",
    "evening": "https://insights.agorainvestimentos.com.br/play/pdf/76923048/detalhe?institution=agorainsights&school=insights"
}

def fetch_top_news():
    """Busca as principais notícias de cada fonte com filtragem temporal."""
    context = []
    print(f"-> Coletando notícias de {len(NEWS_SOURCES)} fontes...")
    now = datetime.now(BRT)
    
    for category, url in NEWS_SOURCES.items():
        try:
            print(f"   - Buscando: {category}")
            from curl_cffi import requests as curl_requests
            # Usa curl_cffi para contornar bloqueios Cloudflare / Anti-Bots
            res = curl_requests.get(url, impersonate="chrome", timeout=15)
            feed = feedparser.parse(res.content)
            if feed.entries:
                for entry in feed.entries[:5]:
                    # Tenta extrair a data da notícia para alertar a IA se for velha
                    pub_date = entry.get('published', 'Data desconhecida')
                    context.append(f"[{category}] DATA: {pub_date} | TÍTULO: {entry.title}: {entry.description if 'description' in entry else ''}")
            else:
                print(f"     ! Feed vazio: {category}")
        except Exception as e:
            print(f"     ! Erro em {category}: {e}")
    return "\n".join(context)

def fetch_premium_wisdom(mode):
    """
    Busca a 'Sabedoria Premium' da Ágora Investimentos usando Requests + PyMuPDF (In-House).
    Extrai o link do PDF diretamente do iframe HTML e processa o texto nativamente.
    """
    if mode not in PREMIUM_SOURCES:
        return ""

    url = PREMIUM_SOURCES[mode]
    print(f"-> Buscando Sabedoria Premium ({mode}): {url}")
    
    try:
        import requests
        import re
        import fitz  # PyMuPDF
        import os
        
        print("   [Premium] Tentando extrair link do PDF do iframe HTML...")
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
        }
        
        html_text = None

        # Motor 1: Requests Nativo (Custo Zero)
        try:
            print("   [Motor 1] Requests nativo...")
            res = requests.get(url, headers=headers, timeout=15)
            if res.ok:
                html_text = res.text
                print("   [Motor 1] Sucesso!")
            else:
                print(f"   [Motor 1] Falha (Status {res.status_code})")
        except Exception as e:
            print(f"   [Motor 1] Exceção: {e}")

        # Motor 2: Jina Reader API (Custo Zero)
        if not html_text:
            print("   [Motor 2] Jina Reader API...")
            try:
                jina_url = f"https://r.jina.ai/{url}"
                jina_key = os.getenv("JINA_API_KEY")
                jina_headers = {"Authorization": f"Bearer {jina_key}"} if jina_key else {}
                res_jina = requests.get(jina_url, headers=jina_headers, timeout=20)
                if res_jina.ok:
                    html_text = res_jina.text
                    print("   [Motor 2] Sucesso via Jina Reader!")
                else:
                    print(f"   [Motor 2] Falha (Status {res_jina.status_code})")
            except Exception as e:
                print(f"   [Motor 2] Exceção: {e}")

        # Motor 3: Firecrawl API (Lifeboat)
        if not html_text:
            print("   [Motor 3] Firecrawl API...")
            try:
                fc_key = os.getenv("FIRECRAWL_API_KEY")
                if fc_key:
                    fc_url = "https://api.firecrawl.dev/v1/scrape"
                    payload = {"url": url, "formats": ["html"]} # Precisamos do HTML pra achar o iframe
                    headers_fc = {"Authorization": f"Bearer {fc_key}", "Content-Type": "application/json"}
                    res_fc = requests.post(fc_url, json=payload, headers=headers_fc, timeout=30)
                    if res_fc.status_code == 200:
                        data = res_fc.json()
                        html_text = data.get("data", {}).get("html", "")
                        print("   [Motor 3] Sucesso via Firecrawl!")
                    else:
                        print(f"   [Motor 3] Falha (Status {res_fc.status_code})")
                else:
                    print("   [Motor 3] Ignorado (FIRECRAWL_API_KEY não configurada)")
            except Exception as e:
                print(f"   [Motor 3] Exceção: {e}")

        if not html_text:
            print("   [Premium] Falha catastrófica: Nenhum motor conseguiu baixar a página.")
            return ""
            
        # Regex para buscar a URL do PDF (ex: https://assets.lms.toolzz.media/...pdf)
        match = re.search(r'file=(https://assets\.lms\.toolzz\.media[^"]+\.pdf)', html_text)
        if not match:
            print("   [Premium] PDF não encontrado no texto extraído.")
            return ""
            
        pdf_url = match.group(1)
        title = f"Relatório Ágora ({mode.capitalize()})"
        
        # 2. Download direto do PDF em memória e extração de texto
        print(f"   [Premium] Baixando e processando PDF nativamente...")
        pdf_res = requests.get(pdf_url, headers=headers, timeout=20)
        
        if not pdf_res.ok:
            print(f"   [Premium] Falha ao baixar o PDF (Status {pdf_res.status_code}).")
            return ""
            
        # Lê o binário em memória usando PyMuPDF
        doc = fitz.open(stream=pdf_res.content, filetype="pdf")
        texto_extraido = ""
        for page in doc:
            texto_extraido += page.get_text() + "\n"
            
        if texto_extraido.strip():
            print(f"   [Premium] Sucesso In-House! ({len(texto_extraido)} caracteres extraídos)")
            return f"\n--- SABEDORIA PREMIUM ÁGORA ({title}) ---\n{texto_extraido}\n"
            
    except Exception as e:
        print(f"   [Premium] Erro ao buscar sabedoria (In-House): {e}")
        
    return ""

# =============================================================================
# [SSG v83.0] INJEÇÃO ESTÁTICA DE CONTEÚDO NO HTML (Compatibilidade AdSense)
# ADR-075: Garante que o Googlebot/AdSense leia o texto editorial sem JS.
# =============================================================================

def inject_static_content(feed_data: dict, html_path: str) -> int:
    """
    Injeta o conteúdo editorial diretamente no HTML estático via marcadores
    TRILHA_STATIC:turno:START/END. Isso permite que robôs de indexação
    (AdSense, Googlebot) leiam o texto sem executar JavaScript.

    Retorna o número de turnos injetados com sucesso (0 se nenhum).
    """
    if not os.path.exists(html_path):
        print(f"   [SSG] ERRO: index.html não encontrado em '{html_path}'.")
        return 0

    with open(html_path, 'r', encoding='utf-8') as f:
        html = f.read()

    turns_injected = 0

    for turn in ['morning', 'evening']:
        article = feed_data.get(turn)
        if not article or not article.get('title') or not article.get('body'):
            continue  # Turno ausente ou incompleto — pula sem erro

        start_marker = f'<!-- TRILHA_STATIC:{turn}:START -->'
        end_marker   = f'<!-- TRILHA_STATIC:{turn}:END -->'

        if start_marker not in html or end_marker not in html:
            print(f"   [SSG] AVISO: Marcadores de '{turn}' ausentes no HTML. Pule este turno.")
            continue

        # Constrói o bloco estático, preservando os IDs para o JS atualizar depois
        new_block = (
            f"{start_marker}\n"
            f'                                <div id="{turn}-date" '
            f'style="display: flex; align-items: center; gap: 0.5rem; '
            f'margin-bottom: 1rem; color: var(--text-muted); font-size: 0.7rem;">\n'
            f'                                    <i class="ph ph-calendar"></i> {article["date"]}\n'
            f'                                </div>\n'
            f'                                <h4 id="{turn}-title" '
            f'style="color: var(--text-main); font-size: 1.1rem; margin-bottom: 1rem;">'
            f'{article["title"]}</h4>\n'
            f'                                <div id="{turn}-body" '
            f'style="color: var(--text-muted); font-size: 0.9rem; line-height: 1.6;">\n'
            f'                                    {article["body"]}\n'
            f'                                </div>\n'
            f'                                {end_marker}'
        )

        # Substituição segura: exige exatamente 1 ocorrência para não corromper o HTML
        pattern = re.compile(
            re.escape(start_marker) + r'.*?' + re.escape(end_marker),
            re.DOTALL
        )
        new_html, n_subs = pattern.subn(new_block, html)

        if n_subs == 1:
            html = new_html
            turns_injected += 1
            body_len = len(article['body'])
            print(f"   [SSG] '{turn}' injetado no HTML ({body_len} chars no corpo).")
        else:
            print(f"   [SSG] AVISO: {n_subs} substituições para '{turn}' (esperado 1). Turno ignorado.")

    if turns_injected > 0:
        with open(html_path, 'w', encoding='utf-8') as f:
            f.write(html)
        print(f"   [SSG] OK {turns_injected} turno(s) gravados no HTML estático.")

    return turns_injected


def _update_sitemap(sitemap_path: str, new_url: str, date_str: str) -> None:
    """Adiciona uma nova URL ao sitemap.xml se ainda não estiver presente."""
    if not os.path.exists(sitemap_path):
        print(f"   [Sitemap] AVISO: sitemap.xml não encontrado em '{sitemap_path}'.")
        return

    with open(sitemap_path, 'r', encoding='utf-8') as f:
        content = f.read()

    if new_url in content:
        print(f"   [Sitemap] URL já indexada: {new_url}")
        return

    new_entry = (
        f'\n  <url>\n'
        f'    <loc>{new_url}</loc>\n'
        f'    <lastmod>{date_str}</lastmod>\n'
        f'    <changefreq>monthly</changefreq>\n'
        f'    <priority>0.7</priority>\n'
        f'  </url>'
    )

    updated = content.replace('</urlset>', new_entry + '\n</urlset>')

    with open(sitemap_path, 'w', encoding='utf-8') as f:
        f.write(updated)

    print(f"   [Sitemap] OK URL adicionada: {new_url}")


def generate_news_archive(article: dict, turn: str, noticias_dir: str, sitemap_path: str):
    """
    Gera uma página HTML estática, SEO-otimizada e AdSense-ready para cada
    turno editorial, construindo o histórico de notícias do site.
    Schema.org NewsArticle garante indexação premium pelo Google.

    Retorna a URL relativa gerada, ou None se já existia ou houve falha.
    """
    if not article or not article.get('title') or not article.get('body'):
        return None

    today_brt  = datetime.now(BRT)
    date_slug  = today_brt.strftime('%Y-%m-%d')

    turn_slugs  = {'morning': 'morning-call', 'coffee': 'coffee-break', 'evening': 'resumo-do-dia'}
    turn_labels = {'morning': 'Morning Call', 'coffee': 'Coffee Break', 'evening': 'Resumo do Dia'}
    turn_slug   = turn_slugs.get(turn, turn)
    turn_label  = turn_labels.get(turn, turn)

    filename = f"{turn_slug}-{date_slug}.html"
    filepath = os.path.join(noticias_dir, filename)
    full_url = f"https://trilhadosjuros.com.br/noticias/{filename}"

    if os.path.exists(filepath):
        print(f"   [Arquivo] Página já existe: {filename}. Pulando.")
        return None

    os.makedirs(noticias_dir, exist_ok=True)

    title        = article['title']
    body_html    = article['body']
    date_display = article.get('date', today_brt.strftime('%d/%m/%Y'))

    # Meta description: texto limpo, máximo 160 chars
    meta_desc = re.sub(r'<[^>]+>', '', body_html)[:160].strip().replace('"', '&quot;')

    # Bloco de anúncio reutilizável (AdSense auto-format)
    adsense_block = (
        '<div style="margin: 2rem 0; text-align: center; min-height: 90px;">\n'
        '                <ins class="adsbygoogle"\n'
        '                     style="display:block"\n'
        '                     data-ad-client="ca-pub-9241818899468539"\n'
        '                     data-ad-slot="auto"\n'
        '                     data-ad-format="auto"\n'
        '                     data-full-width-responsive="true"></ins>\n'
        '                <script>(adsbygoogle = window.adsbygoogle || []).push({});</script>\n'
        '            </div>'
    )

    page_html = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title} | Trilha dos Juros</title>
    <meta name="description" content="{meta_desc}">
    <meta name="robots" content="index, follow">
    <meta property="og:type" content="article">
    <meta property="og:url" content="{full_url}">
    <meta property="og:title" content="{title} | Trilha dos Juros">
    <meta property="og:description" content="{meta_desc}">
    <meta property="og:image" content="https://trilhadosjuros.com.br/assets/favicon.png">
    <link rel="canonical" href="{full_url}">
    <meta name="google-adsense-account" content="ca-pub-9241818899468539">
    <script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-9241818899468539" crossorigin="anonymous"></script>
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600&family=Outfit:wght@400;500;600;700&display=swap" rel="stylesheet">
    <link rel="icon" type="image/png" href="../assets/favicon.png">
    <style>
        *, *::before, *::after {{ box-sizing: border-box; margin: 0; padding: 0; }}
        :root {{
            --bg-deep: #0a0f1a;
            --bg-card: rgba(255,255,255,0.04);
            --border: rgba(255,255,255,0.08);
            --text-main: #e2e8f0;
            --text-muted: #94a3b8;
            --neon-green: #10b981;
            --brand-blue: #3b82f6;
        }}
        body {{
            font-family: 'Inter', sans-serif;
            background: var(--bg-deep);
            color: var(--text-main);
            min-height: 100vh;
            line-height: 1.6;
        }}
        .page-header {{
            background: rgba(0,0,0,0.5);
            border-bottom: 1px solid var(--border);
            padding: 1rem 2rem;
            display: flex;
            align-items: center;
            gap: 1rem;
            position: sticky;
            top: 0;
            z-index: 100;
            backdrop-filter: blur(10px);
        }}
        .logo-link {{
            color: var(--neon-green);
            text-decoration: none;
            font-family: 'Outfit', sans-serif;
            font-weight: 700;
            font-size: 1.1rem;
            display: flex;
            align-items: center;
            gap: 0.4rem;
            transition: opacity 0.2s;
        }}
        .logo-link:hover {{ opacity: 0.8; }}
        .breadcrumb {{ color: var(--text-muted); font-size: 0.82rem; }}
        main {{ max-width: 820px; margin: 0 auto; padding: 3rem 1.5rem 5rem; }}
        .article-header {{ margin-bottom: 2rem; padding-bottom: 1.5rem; border-bottom: 1px solid var(--border); }}
        .article-tag {{
            display: inline-flex; align-items: center; gap: 0.4rem;
            background: rgba(59,130,246,0.12); color: var(--brand-blue);
            border: 1px solid rgba(59,130,246,0.25);
            font-size: 0.72rem; font-weight: 600; text-transform: uppercase; letter-spacing: 1px;
            padding: 0.3rem 0.8rem; border-radius: 20px; margin-bottom: 1rem;
        }}
        h1 {{
            font-family: 'Outfit', sans-serif;
            font-size: clamp(1.4rem, 3.5vw, 1.9rem);
            font-weight: 700;
            color: var(--text-main);
            line-height: 1.3;
            margin-bottom: 1rem;
        }}
        .article-meta {{
            color: var(--text-muted); font-size: 0.8rem;
            display: flex; gap: 1.5rem; flex-wrap: wrap;
        }}
        .article-body {{
            font-size: 0.98rem;
            color: var(--text-muted);
            line-height: 1.8;
        }}
        .article-body p {{ margin-bottom: 1.1rem; }}
        .article-body strong {{ color: var(--text-main); font-weight: 600; }}
        .article-body h2, .article-body h3 {{
            font-family: 'Outfit', sans-serif;
            color: var(--text-main);
            margin: 1.8rem 0 0.8rem;
        }}
        .back-cta {{
            display: inline-flex; align-items: center; gap: 0.5rem;
            color: var(--neon-green); text-decoration: none;
            border: 1px solid rgba(16,185,129,0.3);
            padding: 0.7rem 1.5rem; border-radius: 8px;
            font-size: 0.9rem; font-weight: 500;
            transition: background 0.2s;
            margin-top: 3rem;
        }}
        .back-cta:hover {{ background: rgba(16,185,129,0.08); }}
        footer {{
            text-align: center; padding: 2rem 1rem;
            border-top: 1px solid var(--border);
            color: var(--text-muted); font-size: 0.78rem;
            margin-top: 4rem;
        }}
        footer a {{ color: var(--neon-green); text-decoration: none; }}
        footer a:hover {{ text-decoration: underline; }}
    </style>
</head>
<body>
    <header class="page-header">
        <a href="../index.html" class="logo-link">&#x2197; Trilha dos Juros</a>
        <span class="breadcrumb">/ Not&iacute;cias / {turn_label}</span>
    </header>

    <main>
        <article itemscope itemtype="https://schema.org/NewsArticle">
            <meta itemprop="datePublished" content="{date_slug}">
            <meta itemprop="dateModified" content="{date_slug}">
            <meta itemprop="url" content="{full_url}">

            <div class="article-header">
                <div class="article-tag">&#x26A1; {turn_label} &mdash; Curadoria IA</div>
                <h1 itemprop="headline">{title}</h1>
                <div class="article-meta">
                    <span>&#x1F4C5; {date_display}</span>
                    <span itemprop="author" itemscope itemtype="https://schema.org/Organization">
                        <span itemprop="name">Curadoria Trilha dos Juros</span>
                    </span>
                    <span>trilhadosjuros.com.br</span>
                </div>
            </div>

            {adsense_block}

            <div class="article-body" itemprop="articleBody">
                {body_html}
            </div>

            {adsense_block}

            <a href="../index.html" class="back-cta">&#x2190; Voltar ao Simulador</a>
        </article>
    </main>

    <footer>
        <p>
            &copy; 2026 <a href="../index.html">Trilha dos Juros</a> &mdash; Intelig&ecirc;ncia Financeira.<br>
            Conte&uacute;do gerado por IA (DeepSeek) para fins educativos.
            N&atilde;o constitui recomenda&ccedil;&atilde;o de investimento.
        </p>
    </footer>
</body>
</html>"""

    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(page_html)

    print(f"   [Arquivo] OK Página estática gerada: {filename}")

    # Atualiza o sitemap.xml automaticamente
    _update_sitemap(sitemap_path, full_url, date_slug)

    return f"/noticias/{filename}"


def clean_json_response(text):
    """Extrai e limpa o JSON da resposta da IA de forma robusta."""
    try:
        if not text: return None
        # Tenta encontrar o JSON entre blocos de código markdown
        if "```json" in text:
            text = text.split("```json")[1].split("```")[0]
        elif "```" in text:
            text = text.split("```")[1].split("```")[0]
        
        return json.loads(text.strip())
    except Exception as e:
        print(f"Erro ao extrair JSON: {e}")
        try:
            return json.loads(text.strip())
        except Exception as e:
            print(f"   [editorial_engine] Falha no fallback JSON parse: {e}")
            return None

def ask_llm(prompt, system_prompt="Você é um assistente especializado em finanças."):
    """Chamada direta ao DeepSeek (Provedor Único)."""
    
    if not deepseek_client:
        print("   [IA] ERRO: Cliente DeepSeek não inicializado. Verifique a DEEPSEEK_API_KEY.")
        return None
    
    try:
        print("   [IA] Chamando DeepSeek (Reasoner Core)...")
        response = deepseek_client.chat.completions.create(
            model="deepseek-reasoner",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": prompt},
            ],
            stream=False
        )
        return response.choices[0].message.content
    except Exception as e:
        print(f"   [IA] Falha no DeepSeek: {e}")
        return None

def load_market_snapshot():
    """Carrega dados reais do mercado para injetar no contexto da IA com suporte a overrides manuais."""
    try:
        script_dir = os.path.dirname(os.path.abspath(__file__))
        hg_path = os.path.abspath(os.path.join(script_dir, "..", "3_Front_End", "hg.json"))
        macro_path = os.path.abspath(os.path.join(script_dir, "macro_context.json"))
        
        # 1. Carrega Overrides Manuais (Fonte de Verdade Suprema)
        overrides = {}
        if os.path.exists(macro_path):
            with open(macro_path, "r", encoding="utf-8") as f:
                overrides = json.load(f)

        snapshot = "DADOS REAIS DE MERCADO AGORA (FONTE: HG BRASIL / OVERRIDES):\n"
        
        # 2. Carrega HG Brasil
        if os.path.exists(hg_path):
            with open(hg_path, "r", encoding="utf-8") as f:
                data = json.load(f)
            
            res = data.get("results", {})
            stocks = res.get("stocks", {})
            ibov = stocks.get("IBOVESPA", {})
            nasdaq = stocks.get("NASDAQ", {})
            currencies = res.get("currencies", {})
            usd = currencies.get("USD", {})
            
            taxes = res.get("taxes", [{}])[0]
            selic = taxes.get("selic", "N/A")
            cdi = taxes.get("cdi", "N/A")
            data_date = taxes.get("date", "N/A")
            
            # Alerta de dados obsoletos e Reset de Variações (Anti-Alucinação Temporal)
            today_str = datetime.now(BRT).strftime("%Y-%m-%d")
            is_stale = data_date != today_str
            
            if is_stale:
                snapshot += f"!!! ALERTA CRÍTICO: Os dados numéricos abaixo são de {data_date} (ONTEM/PASSADO). !!!\n"
                snapshot += f"!!! HOJE É {today_str}. NÃO CITE AS VARIAÇÕES ABAIXO COMO SE FOSSEM DE HOJE. !!!\n"
                # Se os dados são velhos, resetamos as variações para 0 no contexto da IA para evitar erros
                ibov_var = "0.00 (DADO OBSOLETO)"
                usd_var = "0.00 (DADO OBSOLETO)"
                nasdaq_var = "0.00 (DADO OBSOLETO)"
            else:
                ibov_var = f"{ibov.get('variation', '0')}%"
                usd_var = f"{usd.get('variation', '0')}%"
                nasdaq_var = f"{nasdaq.get('variation', '0')}%"

            # Aplica Overrides
            selic = float(overrides.get("selic_override", selic))
            cdi = float(overrides.get("cdi_override", cdi))
            
            usd_buy = usd.get('buy', 0)
            usd_buy_fmt = f"{usd_buy:.2f}".replace('.', ',') if isinstance(usd_buy, (int, float)) else str(usd_buy)
            selic_fmt = f"{selic:.2f}".replace('.', ',')
            cdi_fmt = f"{cdi:.2f}".replace('.', ',')

            snapshot += f"- Ibovespa: {ibov.get('points', 'N/A')} pts (Variação: {ibov_var})\n"
            snapshot += f"- Dólar: R$ {usd_buy_fmt} (Variação: {usd_var})\n"
            snapshot += f"- Nasdaq: {nasdaq.get('points', 'N/A')} pts (Variação: {nasdaq_var})\n"
            snapshot += f"- Taxa SELIC: {selic_fmt}%\n"
            snapshot += f"- Taxa CDI: {cdi_fmt}%\n"
            
            if "copom_status" in overrides:
                snapshot += f"- STATUS COPOM: {overrides['copom_status']}\n"
            if "fed_status" in overrides:
                snapshot += f"- STATUS FED: {overrides['fed_status']}\n"

            # Adiciona Commodities via Gist (ADR-001 - Resiliência Total)
            try:
                # Gist ID fixo conforme scraper.py
                GIST_URL = "https://gist.githubusercontent.com/EricMacedo10/09e0576859ee449aec8218405293db20/raw/cota_hoje.json"
                g_res = requests.get(GIST_URL, timeout=10)
                oil_price = "N/A"
                gold_price = "N/A"
                oil_var = "0"
                gold_var = "0"

                if g_res.ok:
                    global_data = g_res.json()
                    oil = global_data.get("oil", {})
                    gold = global_data.get("gold", {})
                    oil_price = oil.get('price', 'N/A')
                    gold_price = gold.get('price', 'N/A')
                    oil_var = oil.get('variation', '0')
                    gold_var = gold.get('variation', '0')

                # APLICA OVERRIDES (Prioridade Máxima)
                oil_price = overrides.get("oil_override", oil_price)
                gold_price = overrides.get("gold_override", gold_price)

                snapshot += f"- Petróleo Brent: US$ {oil_price} (Var: {oil_var}%)\n"
                snapshot += f"- Ouro: US$ {gold_price} (Var: {gold_var}%)\n"
            except Exception as e:
                snapshot += f"- Commodities: Erro na conexão ({e})\n"

            if "additional_facts" in overrides:
                snapshot += "\nFATOS ADICIONAIS OBRIGATÓRIOS (CONTEXTO ATUALIZADO):\n"
                today_str_pt = datetime.now(BRT).strftime("%d/%m/%Y")
                weekday_pt = DIAS_SEMANA.get(datetime.now(BRT).strftime("%A"), "")
                
                for fact in overrides["additional_facts"]:
                    # Sanitização Temporal: Remove menções a datas antigas e injeta a atual
                    sanitized_fact = re.sub(r'(\d{2}/\d{2}/\d{4})', today_str_pt, fact)
                    # Remove menções a dias da semana específicos para evitar conflito (Case Insensitive)
                    for day in DIAS_SEMANA.values():
                        sanitized_fact = re.sub(day, weekday_pt, sanitized_fact, flags=re.IGNORECASE)
                    
                    snapshot += f"- {sanitized_fact}\n"

            return snapshot
    except Exception as e:
        print(f"Erro ao carregar snapshot de mercado: {e}")
    return "Dados de mercado em tempo real indisponíveis no momento."

def generate_editorial(context, mode="morning"):
    """Gera o texto editorial respeitando as regras da CVM."""
    now = datetime.now(BRT)
    current_time = now.strftime("%d de %B, %Y • %H:%Mh")
    market_snapshot = load_market_snapshot()
    
    if mode == "morning":
        tipo = "Morning Call"
        subtitulo = "preparando a abertura do mercado"
    elif mode == "coffee":
        tipo = "Coffee Break"
        subtitulo = "o que aconteceu até o meio-dia"
    else:
        tipo = "Resumo do Dia"
        subtitulo = "fechamento e principais movimentos"
    
    print(f"-> Gerando {tipo}...")
    
    system_prompt = "Você é um Editor Chefe Sênior de Finanças (estilo Bloomberg/Brazil Journal) para a plataforma 'Trilha dos Juros'. Seu texto é brilhante, fluido, usa vocabulário premium e conecta eventos macroeconômicos de forma envolvente e inteligente, fugindo do tom robótico."
    
    # Informações Temporais Precisas (Anti-Alucinação)
    weekday_pt = DIAS_SEMANA.get(now.strftime("%A"), "Data Indefinida")
    date_full = now.strftime("%d/%m/%Y")
    
    prompt = f"""
    Sua missão é escrever um { tipo } ({subtitulo}) baseado nas notícias coletadas agora e nos dados reais do mercado.
    
    --- FÓRMULA DE VERIFICAÇÃO TEMPORAL (CRÍTICO) ---
    - DATA DO SISTEMA: {date_full}
    - DIA DA SEMANA: {weekday_pt}
    - REGRA DE OURO: Se uma notícia coletada abaixo mencionar datas anteriores a {date_full} como 'hoje', 'amanhã' ou 'ontem', ela deve ser tratada como CONTEXTO HISTÓRICO e não como fato atual.
    
    {market_snapshot}
    
    FONTES DE NOTÍCIAS COLETADAS (COM TIMESTAMP):
    {context}
    
    REGRAS CRÍTICAS DE COMPLIANCE E PRECISÃO FATUAL:
    1. Seja estritamente INFORMATIVO e ATUALIZADO. 
    2. NUNCA erre o dia da semana ou a data. Se hoje é {weekday_pt}, aja como tal.
    3. NUNCA use palavras como 'Recomendamos', 'Compre', 'Venda', 'Invista'.
    4. **SABEDORIA PREMIUM (PRIORIDADE NARRATIVA):** Se houver uma seção 'SABEDORIA PREMIUM ÁGORA' acima, utilize as análises e o tom desse relatório para guiar sua narrativa. Ele contém a visão institucional sênior da Ágora Investimentos.
    5. **PROIBIDO INVENTAR PREÇOS (MANDATÓRIO):** Use EXCLUSIVAMENTE os preços do 'DADOS REAIS DE MERCADO' acima. Se o snapshot diz Petróleo a US$ 106, você ESTÁ PROIBIDO de escrever US$ 114, mesmo que as notícias digam isso. Os dados do Snapshot são a VERDADE ABSOLUTA sobre os preços.
    5. **VERDADE MONETÁRIA (CRÍTICO):** Se a Taxa SELIC e o CDI forem informados no snapshot acima (ex: 14,50%), use ESSE VALOR. 
    6. Se o Ibovespa estiver em ~193k a ~196k pontos, ele NÃO está em recorde histórico. Trate o movimento apenas como oscilação diária.
    7. **POLÍTICA INTERNACIONAL (VETO ABSOLUTO):** O presidente atual dos EUA é Joe Biden. É TERMINANTEMENTE PROIBIDO mencionar Donald Trump como presidente ou em qualquer contexto de tomada de decisão executiva. Qualquer notícia de RSS sobre Trump deve ser ignorada ou tratada estritamente como campanha eleitoral futura, NUNCA como governo atual.
    8. **MÉTRICAS E TEMPOS (ZERO-HALLUCINATION):** NUNCA invente períodos temporais (ex: 'maior em X anos', 'pela primeira vez em décadas') ou porcentagens que não estejam explicitamente citadas nas fontes de notícias coletadas. Se não tiver certeza de um recorde ou métrica específica, descreva apenas como 'alta expressiva' ou 'movimento relevante'.
    9. **VIÉS DE NARRATIVA MACRO (REALITY CHECK OBRIGATÓRIO):** O PREÇO MANDA NA NOTÍCIA, NÃO O CONTRÁRIO. Antes de escrever a manchete e a primeira linha, compare o humor global (EUA) com o Ibovespa. Se o Ibovespa estiver negativo (caindo) enquanto o mundo sobe, você DEVE focar no "Descolamento" (Decoupling). É TERMINANTEMENTE PROIBIDO dizer que o mercado está em "forte otimismo", "festa" ou que o Brasil "acompanha o alívio" se a bolsa local está vermelha. Nestes casos, o tom para o Brasil deve refletir a realidade crua: 'Ibovespa na contramão', 'peso das commodities esmaga o índice' ou 'descolamento do exterior'.
    10. **ESTILO FARIA LIMA (ANTI-CLICHÊ):** Evite jargões típicos e robóticos de IA (como 'no cenário dinâmico de hoje', 'em resumo', 'vale ressaltar', 'é importante notar'). Seja direto, institucional e analítico. Use jargões financeiros de forma orgânica (ex: 'realização de lucros', 'aversão a risco', 'flight to quality', 'repique').
    11. **REGRA DE PESO DO ÍNDICE:** Se as notícias falam de queda acentuada do Petróleo (ex: -7%), você deve ligar imediatamente esse fato à queda do Ibovespa, explicando que o peso da Petrobras e do setor de energia arrasta a bolsa brasileira para baixo, mesmo que Nova York esteja subindo.
    12. **REGRA DO SNAPSHOT OBSOLETO (CRÍTICO):** Se o snapshot acima contiver o aviso 'DADO OBSOLETO' ou a data for anterior a {date_full}, você está PROIBIDO de citar as variações numéricas (ex: -2,38%) como se fossem de hoje. Nesses casos, descreva o mercado baseado no sentimento das notícias mais recentes (RSS) e use termos como 'mercado busca direção', 'investidores digerem dados' ou 'expectativa para a abertura', sem cravar a porcentagem de variação da bolsa.
    13. **PRIORIDADE DA VERDADE REAL:** Se o snapshot indicar Ibovespa em ALTA (variação positiva), mas as notícias de RSS (que podem ter sido escritas horas antes ou ontem) falarem em queda, a VERDADE é o snapshot. O preço manda no texto. No caso de conflito, ignore a narrativa da notícia e crie uma nova narrativa que justifique o preço atual (ex: 'apesar do mau humor matutino, a bolsa virou para o campo positivo').
    
    REQUISITOS DE ESTILO E FORMATAÇÃO (QUALIDADE MÁXIMA - "FARIA LIMA"):
    - Escreva como um artigo de alto nível: conecte as notícias em uma narrativa fluida (storytelling financeiro). O texto NÃO PODE parecer gerado por IA.
    - Estruture o texto em parágrafos lógicos: 1. Cenário Global/Macro, 2. Impacto no Brasil (Juros/Dólar/Bolsa), 3. Destaques Corporativos.
    - **ATENÇÃO AO LIDE (Primeiro parágrafo):** Nunca generalize o humor. Se houver descolamento, comece dizendo "Em um dia de mercados descorrelacionados..." ou "Enquanto o exterior sobe, o Brasil sofre com...".
    - Use HTML básico (<strong>, <p>, <ul>, <li>).
    - Aplique a tag <strong> de forma inteligente para destacar nomes de empresas, tickers, taxas e termos chave, tornando a leitura dinâmica e escaneável.
    - O título deve ser curto, chamativo e genial, refletindo o sentimento real do Ibovespa (máx 10 palavras).
    
    FORNEÇA O RESULTADO APENAS COMO JSON PURO NO SEGUINTE FORMATO:
    {{
      "title": "Título do artigo",
      "date": "{current_time}",
      "body": "Conteúdo em HTML"
    }}
    """
    
    response_text = ask_llm(prompt, system_prompt)
    return clean_json_response(response_text)

def generate_educational_pill(context):
    """Gera um termo financeiro educativo baseado no contexto das notícias (Termo do Dia)."""
    print("-> Gerando Pílula de Conhecimento...")
    
    system_prompt = "Você é um educador financeiro didático."
    
    prompt = f"""
    Baseado nas seguintes notícias do mercado financeiro:
    
    {context}
    
    Identifique 1 (um) termo financeiro, econômico ou de mercado importante que apareceu ou está relacionado a essas notícias.
    Sua tarefa é explicar esse termo para investidores iniciantes de forma clara e didática.
    
    FORNEÇA O RESULTADO APENAS COMO JSON PURO NO SEGUINTE FORMATO:
    {{
      "term": "Termo Escolhido",
      "definition": "Explicação didática do termo (2 a 4 frases)."
    }}
    """
    
    response_text = ask_llm(prompt, system_prompt)
    return clean_json_response(response_text)

def main(forced_turn=None):
    """
    Motor Editorial Principal.
    
    Args:
        forced_turn: Se fornecido ('morning', 'coffee', 'evening'), gera APENAS
                     esse turno, ignorando a detecção de janela de tempo.
                     Se None, usa o comportamento legado (detecção por hora BRT).
    """
    print("[Senior Mode] Iniciando Motor Editorial DeepSeek...")
    
    if forced_turn:
        print(f"[MODO ISOLADO] Turno forçado via argumento: --turn {forced_turn}")
    else:
        print("[MODO LEGADO] Sem argumento --turn. Detecção automática por hora BRT.")
    
    if not deepseek_client:
        print("ABORTANDO: Sem cliente DeepSeek. Configure DEEPSEEK_API_KEY.")
        return
    
    # Caminho do feed (Baseado na localização do script para ser resiliente)
    script_dir = os.path.dirname(os.path.abspath(__file__))
    output_path = os.path.abspath(os.path.join(script_dir, "..", "3_Front_End", "editorial_feed.json"))
    
    # --- CARREGA FEED EXISTENTE ---
    feed_data = {"morning": None, "coffee": None, "evening": None, "daily_term": None}
    if os.path.exists(output_path):
        try:
            with open(output_path, "r", encoding="utf-8") as f:
                feed_data = json.load(f)
            
            # --- PROTOCOLO DE LIMPEZA DE DADOS OBSOLETOS (ANTI-ZOMBIE) ---
            today_date_str = datetime.now(BRT).strftime("%d/%m/%Y")
            stale_found = False
            for turn in ["morning", "coffee", "evening"]:
                article = feed_data.get(turn)
                if article and "date" in article and today_date_str not in article["date"]:
                    print(f"   [Limpeza] Removendo artigo obsoleto de {turn} ({article['date']})")
                    feed_data[turn] = None
                    stale_found = True
            
            if stale_found:
                print("-> Cache de notícias limpo para o novo dia.")

            print("-> Feed existente carregado.")
        except Exception as e:
            print(f"-> Aviso: Erro ao carregar feed anterior: {e}")

    news_context = fetch_top_news()
    if not news_context:
        print("Aviso: Nenhuma notícia encontrada.")
        return

    current_brt_time = datetime.now(BRT)
    current_brt_hour_float = current_brt_time.hour + current_brt_time.minute / 60.0
    feed_data["last_update"] = current_brt_time.isoformat()

    # Data de hoje para verificação (formato: 02/05/2026)
    today_date_str = current_brt_time.strftime("%d/%m/%Y")

    def should_generate(turn_key):
        """Verifica se já existe um artigo para o turno hoje."""
        article = feed_data.get(turn_key)
        if not article or "date" not in article:
            return True
        return today_date_str not in article["date"]

    # === MODO ISOLADO (GitHub Actions com --turn) ===
    # TRAVA TEMPORAL DE SEGURANÇA (ADR-056 | ADR-061): Mesmo com --turn forçado, cada turno
    # respeita janelas BRT rígidas para NUNCA gerar conteúdo fora do contexto de mercado.
    # Morning: >= 05:00 BRT (sem limite superior antes de 14:00)
    # Coffee:  >= 11:00 BRT (sem limite superior — ADR-061: extendido para absorver atrasos de fila)
    # Evening: >= 17:30 BRT (proteção para não publicar fechamento com mercado aberto)
    if forced_turn:
        if forced_turn == "morning":
            if current_brt_hour_float < 5.0:
                print(f"-> [TRAVA TEMPORAL] Morning Call BLOQUEADO: hora atual BRT = {current_brt_hour_float:.2f} (limite: >= 5:00). Geração prematura proibida. Abortando.")
            elif not should_generate("morning"):
                print(f"-> [ISOLADO] Turno 'morning' já existe para hoje. Nada a fazer.")
            else:
                print("-> [ISOLADO] Gerando MORNING CALL...")
                premium_wisdom = fetch_premium_wisdom("morning")
                call = generate_editorial(news_context + premium_wisdom, mode="morning")
                if call:
                    call["date"] = f"{today_date_str} • 08:30h"
                    feed_data["morning"] = call
                    print("-> [ISOLADO] Morning Call gerado com sucesso.")
                else:
                    print("-> [ISOLADO] FALHA ao gerar Morning Call.")
                
                # Pílula de Conhecimento — gerada junto com o Morning (primeiro turno do dia)
                if not feed_data.get("daily_term") or today_date_str not in feed_data.get("last_update_date", ""):
                    daily_term = generate_educational_pill(news_context)
                    if daily_term:
                        feed_data["daily_term"] = daily_term
                        feed_data["last_update_date"] = today_date_str
                    
        elif forced_turn == "coffee":
            if current_brt_hour_float < 11.0:
                print(f"-> [TRAVA TEMPORAL] Coffee Break BLOQUEADO: hora atual BRT = {current_brt_hour_float:.2f} (limite: >= 11:00). Geração prematura proibida. Abortando.")
            elif not should_generate("coffee"):
                print(f"-> [ISOLADO] Turno 'coffee' já existe para hoje. Nada a fazer.")
            else:
                print("-> [ISOLADO] Gerando COFFEE BREAK...")
                call = generate_editorial(news_context, mode="coffee")
                if call:
                    call["date"] = f"{today_date_str} • 12:00h"
                    feed_data["coffee"] = call
                    print("-> [ISOLADO] Coffee Break gerado com sucesso.")
                else:
                    print("-> [ISOLADO] FALHA ao gerar Coffee Break.")
                
        elif forced_turn == "evening":
            if current_brt_hour_float < 17.5:
                print(f"-> [TRAVA TEMPORAL] Resumo do Dia BLOQUEADO: hora atual BRT = {current_brt_hour_float:.2f} (limite: >= 17:30). O mercado B3 ainda está ABERTO. Abortando.")
            elif not should_generate("evening"):
                print(f"-> [ISOLADO] Turno 'evening' já existe para hoje. Nada a fazer.")
            else:
                print("-> [ISOLADO] Gerando RESUMO DO DIA...")
                premium_wisdom = fetch_premium_wisdom("evening")
                call = generate_editorial(news_context + premium_wisdom, mode="evening")
                if call:
                    call["date"] = f"{today_date_str} • 18:00h"
                    feed_data["evening"] = call
                    print("-> [ISOLADO] Resumo do Dia gerado com sucesso.")
                else:
                    print("-> [ISOLADO] FALHA ao gerar Resumo do Dia.")
        else:
            print(f"-> [ISOLADO] Turno '{forced_turn}' é inválido. Nada a fazer.")
    
    # === MODO LEGADO (Execução local sem argumento) ===
    else:
        # Morning Call: Gera se não existe hoje e estamos na janela matutina (das 05:00h às 11:30h BRT)
        if should_generate("morning") and (5.0 <= current_brt_hour_float < 11.5):
            print("-> Turno Detectado: MATUTINO")
            premium_wisdom = fetch_premium_wisdom("morning")
            call = generate_editorial(news_context + premium_wisdom, mode="morning")
            if call:
                call["date"] = f"{today_date_str} • 08:30h"
                feed_data["morning"] = call
                
        # Coffee Break: Gera se não existe hoje e estamos na janela intermediária.
        # ADR-061: Limite superior extendido de 16:30 → 20:00 BRT para absorver atrasos
        # crônicos de fila do GitHub Actions (documentados em ADR-051/ADR-060).
        # Evening só começa às 17:30, então não há risco de sobreposição com Coffee até 20:00.
        if should_generate("coffee") and (11.5 <= current_brt_hour_float < 20.0):
            print("-> Turno Detectado: INTERMEDIÁRIO")
            call = generate_editorial(news_context, mode="coffee")
            if call:
                call["date"] = f"{today_date_str} • 12:00h"
                feed_data["coffee"] = call

        # Resumo do Dia: Gera se não existe hoje e estamos na janela vespertina/noturna (a partir das 17:30h BRT)
        if should_generate("evening") and (current_brt_hour_float >= 17.5):
            print("-> Turno Detectado: VESPERTINO")
            premium_wisdom = fetch_premium_wisdom("evening")
            call = generate_editorial(news_context + premium_wisdom, mode="evening")
            if call:
                call["date"] = f"{today_date_str} • 18:00h"
                feed_data["evening"] = call

        # Gera a Pílula de Conhecimento (uma vez ao dia)
        if not feed_data.get("daily_term") or today_date_str not in feed_data.get("last_update_date", ""):
            daily_term = generate_educational_pill(news_context)
            if daily_term:
                feed_data["daily_term"] = daily_term
                feed_data["last_update_date"] = today_date_str

    
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(feed_data, f, ensure_ascii=False, indent=2)
    
    print(f"Sucesso! Feed gravado em: {output_path}")

    # =========================================================================
    # [SSG v83.0] INJEÇÃO ESTÁTICA + GERAÇÃO DE ARQUIVO DE NOTÍCIAS
    # Encapsulado em try/except: uma falha aqui NUNCA aborta o feed principal.
    # =========================================================================
    try:
        html_path    = os.path.abspath(os.path.join(script_dir, "..", "3_Front_End", "index.html"))
        noticias_dir = os.path.abspath(os.path.join(script_dir, "..", "3_Front_End", "noticias"))
        sitemap_path = os.path.abspath(os.path.join(script_dir, "..", "3_Front_End", "sitemap.xml"))

        print("\n[SSG] Iniciando injeção estática de conteúdo no HTML...")
        inject_static_content(feed_data, html_path)

        print("[Arquivo] Gerando páginas de notícias para indexação...")
        for turn in ["morning", "evening"]:
            article = feed_data.get(turn)
            if article:
                generate_news_archive(article, turn, noticias_dir, sitemap_path)
    except Exception as e:
        print(f"   [SSG] AVISO NÃO-CRÍTICO: Falha no bloco SSG/Arquivo: {e}")
        print("   [SSG] O feed principal já foi gravado. Continuando sem SSG.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Motor Editorial DeepSeek - Trilha dos Juros")
    parser.add_argument(
        "--turn",
        choices=["morning", "coffee", "evening"],
        default=None,
        help="Força a geração de um turno específico, ignorando a detecção por hora. "
             "Usado pelos GitHub Actions isolados."
    )
    args = parser.parse_args()
    main(forced_turn=args.turn)

