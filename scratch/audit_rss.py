import feedparser

sources = {
    "Brasil_Investing": "https://br.investing.com/rss/news_25.rss",
    "InfoMoney": "https://www.infomoney.com.br/feed/",
    "Valor_Economico": "https://valor.globo.com/rss/valor/",
}

for name, url in sources.items():
    print(f"\n--- {name} ---")
    feed = feedparser.parse(url)
    for entry in feed.entries[:3]:
        print(f"TÍTULO: {entry.title}")
