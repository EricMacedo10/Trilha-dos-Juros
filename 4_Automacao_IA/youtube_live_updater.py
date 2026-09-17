"""
youtube_live_updater.py — Trilha dos Juros (v2.0)

Robô de atualização diária das lives da Ágora Investimentos.
Busca automaticamente os IDs e os temas/títulos dinâmicos do dia via YouTube Data API v3
(com fallback ultra-resiliente via RSS público oficial) e salva em 3_Front_End/youtube_lives.json.

Cron: Roda 3x ao dia via GitHub Actions (07:45, 08:45, 17:45 BRT).
"""

import os
import re
import json
import urllib.request
import urllib.parse
import xml.etree.ElementTree as ET
from datetime import datetime, timezone, timedelta

# Fuso Horário BRT (Brasília)
BRT = timezone(timedelta(hours=-3))

# Canal Ágora Investimentos (YouTube Channel ID)
AGORA_CHANNEL_ID = "UCWbptFn7mT9OMHX4ErtenJg"

# Chave da YouTube Data API v3 (injetada via GitHub Secret)
YOUTUBE_API_KEY = os.getenv("YOUTUBE_API_KEY")

# Programação das lives (busca por palavra-chave no título)
LIVES_CONFIG = [
    {
        "id": "morning_call",
        "titulo_display": "Morning Call",
        "horario": "08h30",
        "keywords": ["Morning Call", "Morning"],
        "descricao": "Análise pré-abertura do mercado com especialistas da Ágora Investimentos.",
        "categoria_label": "Ao Vivo · 08h30"
    },
    {
        "id": "sala_do_trade",
        "titulo_display": "Sala do Trade",
        "horario": "09h00",
        "keywords": ["Sala do Trade", "Day Trade", "Trade ao Vivo"],
        "descricao": "Operações ao vivo e análise técnica do mercado em tempo real.",
        "categoria_label": "Ao Vivo · 09h00"
    },
    {
        "id": "fechamento",
        "titulo_display": "Fechamento de Mercado",
        "horario": "18h00",
        "keywords": ["Fechamento de Mercado", "Fechamento"],
        "descricao": "Resumo do pregão e perspectivas para o próximo dia de mercado.",
        "categoria_label": "Ao Vivo · 18h00"
    }
]

# Dados de fallback quando nenhuma fonte dinâmica responder
FALLBACK_DATA = {
    "morning_call": {
        "video_id": "ex_aulRjo3o",
        "titulo_completo": "Morning Call - Análise Pré-Abertura",
        "tema_do_dia": "Análise de Pré-Abertura"
    },
    "sala_do_trade": {
        "video_id": "GKPhBApnJS8",
        "titulo_completo": "Sala do Trade – Day Trade ao Vivo",
        "tema_do_dia": "Operações e Análise Técnica"
    },
    "fechamento": {
        "video_id": "vnbkdP8QDjI",
        "titulo_completo": "Fechamento de Mercado - Resumo do Pregão",
        "tema_do_dia": "Resumo do Pregão & Perspectivas"
    }
}

OUTPUT_PATH = "3_Front_End/youtube_lives.json"


def extract_live_topic(raw_title: str, program_name: str) -> str:
    """
    Extrai a manchete/tema dinâmico do dia a partir do título do YouTube.
    Exemplos:
      'Morning Call - Sobe lá e cai cá - 16/09' -> 'Sobe lá e cai cá'
      'Fechamento de Mercado - Petrobras compensa aversão ao risco... - 15/09' -> 'Petrobras compensa...'
      'Sala do Trade – Day Trade ao Vivo – Índices, Ações e Dólar – 16/09' -> 'Day Trade ao Vivo – Índices, Ações e Dólar'
      'Fechamento de Mercado - 17/09' -> 'Fechamento de Mercado'
    """
    if not raw_title:
        return program_name

    # 1. Remove sufixo de data no final (ex: ' - 16/09', ' – 16/09/2026', ' | 16/09')
    cleaned = re.sub(r'[\s\-|–—:]+\d{1,2}/\d{1,2}(?:/\d{2,4})?\s*$', '', raw_title, flags=re.IGNORECASE).strip()

    # Se após remover a data restou apenas o nome do programa, retorna o próprio nome do programa
    if cleaned.lower() in [program_name.lower(), "fechamento", "fechamento de mercado", "morning call", "sala do trade"]:
        return program_name

    # 2. Remove prefixo do programa se acompanhado de separador (ex: 'Morning Call - ', 'Fechamento de Mercado – ')
    prefix_pat = r'^(?:' + re.escape(program_name) + r'|Morning\s*Call|Fechamento\s+de\s+Mercado|Fechamento|Sala\s+do\s+Trade)\s*[\-|–—:]+\s*'
    cleaned = re.sub(prefix_pat, '', cleaned, flags=re.IGNORECASE).strip()

    # 3. Limpeza final de traços ou pontuação inicial/final
    cleaned = re.sub(r'^[\s\-|–—:]+|[\s\-|–—:]+$', '', cleaned).strip()

    return cleaned if cleaned else program_name


def fetch_channel_streams_tab(channel_handle="@AgoraInvestimentos") -> list[dict]:
    """
    Busca todas as transmissões da aba /streams do canal (ao vivo, agendadas e recentes).
    Custo de API: 0 unidades. Ultra-resiliente contra limitações de cota e captura eventos agendados.
    """
    url = f"https://www.youtube.com/{channel_handle}/streams"
    req = urllib.request.Request(
        url,
        headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"}
    )
    try:
        with urllib.request.urlopen(req, timeout=12) as resp:
            html = resp.read().decode('utf-8')
        
        init_data_match = re.search(r'var ytInitialData = ({.*?});</script>', html)
        if not init_data_match:
            return []
        
        data = json.loads(init_data_match.group(1))
        tabs = data.get('contents', {}).get('twoColumnBrowseResultsRenderer', {}).get('tabs', [])
        streams = []
        for tab in tabs:
            tab_title = tab.get('tabRenderer', {}).get('title', '')
            if tab_title in ['Ao vivo', 'Streams', 'Live']:
                contents = tab.get('tabRenderer', {}).get('content', {}).get('richGridRenderer', {}).get('contents', [])
                for item in contents:
                    content = item.get('richItemRenderer', {}).get('content', {})
                    lockup = content.get('lockupViewModel', {})
                    metadata = lockup.get('metadata', {}).get('lockupMetadataViewModel', {})
                    title = metadata.get('title', {}).get('content', '')
                    renderer_context = lockup.get('rendererContext', {})
                    video_id = renderer_context.get('commandContext', {}).get('onTap', {}).get('innertubeCommand', {}).get('watchEndpoint', {}).get('videoId', '')
                    if video_id and title:
                        streams.append({"video_id": video_id, "title": title})
        return streams
    except Exception as e:
        print(f"  ! Aviso: Falha ao consultar aba /streams pública: {e}")
        return []


def fetch_channel_rss_videos() -> list[dict]:
    """
    Busca os últimos 15 vídeos publicados no canal via RSS público oficial (Custo 0 de API).
    Camada de segurança e alta disponibilidade.
    """
    url = f"https://www.youtube.com/feeds/videos.xml?channel_id={AGORA_CHANNEL_ID}"
    req = urllib.request.Request(
        url,
        headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"}
    )
    try:
        with urllib.request.urlopen(req, timeout=10) as resp:
            tree = ET.fromstring(resp.read())
            ns = {'atom': 'http://www.w3.org/2005/Atom', 'yt': 'http://www.youtube.com/xml/schemas/2015'}
            items = []
            for entry in tree.findall('atom:entry', ns):
                title_elem = entry.find('atom:title', ns)
                vid_elem = entry.find('yt:videoId', ns)
                if title_elem is not None and vid_elem is not None:
                    items.append({
                        "video_id": (vid_elem.text or "").strip(),
                        "title": (title_elem.text or "").strip()
                    })
            return items
    except Exception as e:
        print(f"  ! Aviso: Falha ao consultar feed RSS público: {e}")
        return []


def search_live(keywords: list[str], program_name: str, cached_streams: list[dict], cached_rss_videos: list[dict]) -> dict | None:
    """
    Busca uma live ativa ou agendada com seu título e tema dinâmico.
    Pipeline em cascata:
      1. YouTube Aba /streams Oficial (Custo: 0 unidades — captura agendadas, ativas e recentes)
      2. YouTube Data API v3 (Playlist de Uploads - Custo: 1 unidade)
      3. YouTube Data API v3 (Live ativa - Custo: 100 unidades)
      4. YouTube Data API v3 (Live agendada - Custo: 100 unidades)
      5. YouTube RSS Feed Público (Custo: 0 unidades - Resiliência total)
    """
    # --- ETAPA 1: Aba /streams Pública Oficial (Custo Zero e Máxima Resiliência) ---
    for kw in keywords:
        kw_lower = kw.lower()
        for item in cached_streams:
            raw_title = item.get("title", "")
            if kw_lower in raw_title.lower():
                video_id = item["video_id"]
                topic = extract_live_topic(raw_title, program_name)
                print(f"  [ABA /STREAMS PÚBLICA] '{kw}' -> {video_id} | Tema: '{topic}'")
                return {
                    "video_id": video_id,
                    "titulo_completo": raw_title,
                    "tema_do_dia": topic
                }

    # --- ETAPA 2, 3 e 4: Se YOUTUBE_API_KEY estiver configurada ---
    if YOUTUBE_API_KEY:
        uploads_playlist_id = AGORA_CHANNEL_ID.replace("UC", "UU", 1)

        # 1. Busca nos últimos uploads da playlist
        for kw in keywords:
            params = urllib.parse.urlencode({
                "part": "snippet",
                "playlistId": uploads_playlist_id,
                "maxResults": "15",
                "key": YOUTUBE_API_KEY
            })
            url = f"https://www.googleapis.com/youtube/v3/playlistItems?{params}"

            try:
                with urllib.request.urlopen(url, timeout=10) as res:
                    data = json.loads(res.read())
                    items = data.get("items", [])
                    kw_lower = kw.lower()
                    for item in items:
                        raw_title = item["snippet"]["title"]
                        if kw_lower in raw_title.lower():
                            video_id = item["snippet"]["resourceId"]["videoId"]
                            topic = extract_live_topic(raw_title, program_name)
                            print(f"  [API PLAYLIST] '{kw}' -> {video_id} | Tema: '{topic}'")
                            return {
                                "video_id": video_id,
                                "titulo_completo": raw_title,
                                "tema_do_dia": topic
                            }
            except Exception as e:
                print(f"  ! Erro na busca (API playlist) '{kw}': {e}")

        # 2. Busca live ativa
        for kw in keywords:
            params = urllib.parse.urlencode({
                "part": "snippet",
                "channelId": AGORA_CHANNEL_ID,
                "type": "video",
                "eventType": "live",
                "q": kw,
                "maxResults": "1",
                "key": YOUTUBE_API_KEY
            })
            url = f"https://www.googleapis.com/youtube/v3/search?{params}"

            try:
                with urllib.request.urlopen(url, timeout=10) as res:
                    data = json.loads(res.read())
                    items = data.get("items", [])
                    if items:
                        video_id = items[0]["id"]["videoId"]
                        raw_title = items[0]["snippet"]["title"]
                        topic = extract_live_topic(raw_title, program_name)
                        print(f"  [API AO VIVO] '{kw}' -> {video_id} | Tema: '{topic}'")
                        return {
                            "video_id": video_id,
                            "titulo_completo": raw_title,
                            "tema_do_dia": topic
                        }
            except urllib.error.HTTPError as e:
                print(f"  ! Erro na busca (API live) '{kw}': HTTP Error {e.code}")
            except Exception as e:
                print(f"  ! Erro na busca (API live) '{kw}': {e}")

        # 3. Busca live agendada (upcoming)
        for kw in keywords:
            params = urllib.parse.urlencode({
                "part": "snippet",
                "channelId": AGORA_CHANNEL_ID,
                "type": "video",
                "eventType": "upcoming",
                "q": kw,
                "maxResults": "1",
                "key": YOUTUBE_API_KEY
            })
            url = f"https://www.googleapis.com/youtube/v3/search?{params}"

            try:
                with urllib.request.urlopen(url, timeout=10) as res:
                    data = json.loads(res.read())
                    items = data.get("items", [])
                    if items:
                        video_id = items[0]["id"]["videoId"]
                        raw_title = items[0]["snippet"]["title"]
                        topic = extract_live_topic(raw_title, program_name)
                        print(f"  [API AGENDADA] '{kw}' -> {video_id} | Tema: '{topic}'")
                        return {
                            "video_id": video_id,
                            "titulo_completo": raw_title,
                            "tema_do_dia": topic
                        }
            except urllib.error.HTTPError as e:
                print(f"  ! Erro na busca (API upcoming) '{kw}': HTTP Error {e.code}")
            except Exception as e:
                print(f"  ! Erro na busca (API upcoming) '{kw}': {e}")

    # --- ETAPA 4: Fallback de alta disponibilidade via RSS Público (Custo Zero) ---
    for kw in keywords:
        kw_lower = kw.lower()
        for item in cached_rss_videos:
            raw_title = item.get("title", "")
            if kw_lower in raw_title.lower():
                video_id = item["video_id"]
                topic = extract_live_topic(raw_title, program_name)
                print(f"  [RSS FEED PÚBLICO] '{kw}' -> {video_id} | Tema: '{topic}'")
                return {
                    "video_id": video_id,
                    "titulo_completo": raw_title,
                    "tema_do_dia": topic
                }

    return None


def build_output(results: dict) -> dict:
    """Monta o JSON final enriquecido para o frontend."""
    now_brt = datetime.now(BRT)
    lives = []
    for cfg in LIVES_CONFIG:
        cfg_id = cfg["id"]
        found = results.get(cfg_id)
        is_fallback = found is None

        if not is_fallback:
            video_id = found["video_id"]
            titulo_completo = found.get("titulo_completo") or cfg["titulo_display"]
            tema_do_dia = found.get("tema_do_dia") or cfg["titulo_display"]
        else:
            fb = FALLBACK_DATA.get(cfg_id, {})
            video_id = fb.get("video_id", "")
            titulo_completo = fb.get("titulo_completo", cfg["titulo_display"])
            tema_do_dia = fb.get("tema_do_dia", cfg["titulo_display"])

        lives.append({
            "id": cfg_id,
            "video_id": video_id,
            "is_fallback": is_fallback,
            "titulo_display": cfg["titulo_display"],
            "tema_do_dia": tema_do_dia,
            "titulo_completo": titulo_completo,
            "descricao": cfg["descricao"],
            "categoria_label": cfg["categoria_label"],
            "horario": cfg["horario"]
        })

    return {
        "_updated_at": now_brt.strftime("%Y-%m-%dT%H:%M:%S-03:00"),
        "_date": now_brt.strftime("%d/%m/%Y"),
        "lives": lives
    }


def main():
    now_brt = datetime.now(BRT)
    print(f"\n{'='*60}")
    print(f" YouTube Live Updater (v2.0 - Dinâmico) — Trilha dos Juros")
    print(f" Data/Hora BRT: {now_brt.strftime('%d/%m/%Y %H:%M:%S')}")
    print(f"{'='*60}\n")

    # 1. Pré-carrega a aba pública /streams do canal (captura lives agendadas, ativas e recentes)
    cached_streams = fetch_channel_streams_tab()
    print(f"-> Aba /streams do canal carregada com {len(cached_streams)} transmissões.")

    # 2. Pré-carrega o RSS público do canal (camada secundária de redundância)
    cached_rss_videos = fetch_channel_rss_videos()
    print(f"-> Feed RSS do canal carregado com {len(cached_rss_videos)} vídeos recentes.")

    results = {}
    for cfg in LIVES_CONFIG:
        print(f"\n-> Buscando: {cfg['titulo_display']} ({cfg['horario']})")
        live_data = search_live(cfg["keywords"], cfg["titulo_display"], cached_streams, cached_rss_videos)
        results[cfg["id"]] = live_data
        if live_data:
            print(f"   OK: https://youtube.com/live/{live_data['video_id']}")
        else:
            fb = FALLBACK_DATA.get(cfg["id"], {})
            print(f"   FALLBACK: {fb.get('video_id')}")

    output = build_output(results)

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        json.dump(output, f, ensure_ascii=False, indent=2)

    fallbacks = sum(1 for live in output["lives"] if live["is_fallback"])
    print(f"\n{'='*60}")
    print(f" Resultado: {len(output['lives'])} lives | {fallbacks} fallbacks")
    print(f" Arquivo salvo: {OUTPUT_PATH}")
    print(f"{'='*60}\n")


if __name__ == "__main__":
    main()
