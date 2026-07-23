"""
youtube_live_updater.py — Trilha dos Juros (v1.0)

Robô de atualização diária das lives da Ágora Investimentos.
Busca automaticamente os IDs das lives do dia via YouTube Data API v3
e salva em 3_Front_End/youtube_lives.json para consumo do frontend.

Cron: Roda 3x ao dia via GitHub Actions (07:45, 08:45, 17:45 BRT).
"""

import os
import json
import urllib.request
import urllib.parse
from datetime import datetime, timezone, timedelta

# Fuso Horário BRT (Brasília)
BRT = timezone(timedelta(hours=-3))

# Canal Ágora Investimentos (YouTube Channel ID)
# Obtido via tag canonical da página /@AgoraInvestimentos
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

# IDs de fallback (último link funcional — atualizados manualmente quando necessário)
FALLBACK_IDS = {
    "morning_call":  "ex_aulRjo3o",
    "sala_do_trade": "GKPhBApnJS8",
    "fechamento":    "vnbkdP8QDjI"
}

OUTPUT_PATH = "3_Front_End/youtube_lives.json"


def search_live(keywords: list[str]) -> str | None:
    """
    Busca na YouTube Data API v3 por uma live ativa ou agendada do canal Ágora.
    Tenta cada keyword em sequência e retorna o primeiro videoId encontrado.
    """
    if not YOUTUBE_API_KEY:
        print("ERRO: YOUTUBE_API_KEY não configurada. Usando fallback.")
        return None

    for kw in keywords:
        params = urllib.parse.urlencode({
            "part": "snippet",
            "channelId": AGORA_CHANNEL_ID,
            "type": "video",
            "eventType": "live",       # lives em andamento agora
            "order": "date",
            "q": kw,
            "maxResults": "1",
            "key": YOUTUBE_API_KEY
        })
        url = f"https://www.googleapis.com/youtube/v3/search?{params}"

        try:
    # PRIMEIRA TENTATIVA (Custo: 1 unidade | Sem delay de indexação):
    # Busca direta nos últimos 15 vídeos lançados (Playlist de Uploads)
    uploads_playlist_id = AGORA_CHANNEL_ID.replace("UC", "UU", 1)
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
                    titulo = item["snippet"]["title"].lower()
                    if kw_lower in titulo:
                        video_id = item["snippet"]["resourceId"]["videoId"]
                        print(f"  [PLAYLIST UPLOADS] '{kw}' -> {video_id}")
                        return video_id
        except Exception as e:
            print(f"  ! Erro na busca (playlist) '{kw}': {e}")

    # SEGUNDA TENTATIVA (Custo: 100 unidades | Fallback para lives ativas):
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
                    print(f"  [AO VIVO] '{kw}' -> {video_id}")
                    return video_id
        except urllib.error.HTTPError as e:
            # Não imprime stack completo, apenas o código para limpeza de log
            print(f"  ! Erro na busca '{kw}': HTTP Error {e.code}")
        except Exception as e:
            print(f"  ! Erro na busca '{kw}': {e}")

    # TERCEIRA TENTATIVA (Custo: 100 unidades | Fallback para lives agendadas):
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
                    print(f"  [AGENDADA] '{kw}' -> {video_id}")
                    return video_id
        except urllib.error.HTTPError as e:
            print(f"  ! Erro na busca (upcoming) '{kw}': HTTP Error {e.code}")
        except Exception as e:
            print(f"  ! Erro na busca (upcoming) '{kw}': {e}")

    return None  # Nenhum vídeo encontrado


def build_output(results: dict) -> dict:
    """Monta o JSON final para o frontend."""
    now_brt = datetime.now(BRT)
    return {
        "_updated_at": now_brt.strftime("%Y-%m-%dT%H:%M:%S-03:00"),
        "_date": now_brt.strftime("%d/%m/%Y"),
        "lives": [
            {
                "id": cfg["id"],
                "video_id": results.get(cfg["id"]) or FALLBACK_IDS[cfg["id"]],
                "is_fallback": results.get(cfg["id"]) is None,
                "titulo_display": cfg["titulo_display"],
                "descricao": cfg["descricao"],
                "categoria_label": cfg["categoria_label"],
                "horario": cfg["horario"]
            }
            for cfg in LIVES_CONFIG
        ]
    }


def main():
    now_brt = datetime.now(BRT)
    print(f"\n{'='*55}")
    print(f" YouTube Live Updater — Trilha dos Juros")
    print(f" Data/Hora BRT: {now_brt.strftime('%d/%m/%Y %H:%M:%S')}")
    print(f"{'='*55}\n")

    results = {}
    for cfg in LIVES_CONFIG:
        print(f"-> Buscando: {cfg['titulo_display']} ({cfg['horario']})")
        video_id = search_live(cfg["keywords"])
        results[cfg["id"]] = video_id
        if video_id:
            print(f"   OK: https://youtube.com/live/{video_id}")
        else:
            print(f"   FALLBACK: {FALLBACK_IDS[cfg['id']]}")

    output = build_output(results)

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        json.dump(output, f, ensure_ascii=False, indent=2)

    fallbacks = sum(1 for live in output["lives"] if live["is_fallback"])
    print(f"\n{'='*55}")
    print(f" Resultado: {len(output['lives'])} lives | {fallbacks} fallbacks")
    print(f" Arquivo salvo: {OUTPUT_PATH}")
    print(f"{'='*55}\n")


if __name__ == "__main__":
    main()
