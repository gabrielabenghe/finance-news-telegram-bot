from app.config import get_settings
from app.services.analysis import create_market_digest
from app.services.market_data import get_price_movements
from app.services.news import get_finance_news
from app.services.telegram import send_telegram_message


def build_and_send_digest() -> str:
    settings = get_settings()
    headlines = get_finance_news(settings.news_symbols)
    movements = get_price_movements(settings.news_symbols)
    digest = create_market_digest(headlines=headlines, movements=movements)
    send_telegram_message(digest)
    return digest


if __name__ == "__main__":
    print(build_and_send_digest())

