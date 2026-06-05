import feedparser


def get_finance_news(symbols: list[str], limit_per_symbol: int = 3) -> list[dict]:
    headlines = []

    for symbol in symbols:
        feed_url = f"https://feeds.finance.yahoo.com/rss/2.0/headline?s={symbol}&region=US&lang=en-US"
        feed = feedparser.parse(feed_url)

        for entry in feed.entries[:limit_per_symbol]:
            headlines.append(
                {
                    "symbol": symbol,
                    "title": entry.get("title", "Untitled"),
                    "link": entry.get("link", ""),
                    "published": entry.get("published", ""),
                }
            )

    return headlines
