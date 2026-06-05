from functools import lru_cache
from os import getenv

from dotenv import load_dotenv


load_dotenv()


class Settings:
    def __init__(self) -> None:
        self.openai_api_key = getenv("OPENAI_API_KEY", "")
        self.openai_model = getenv("OPENAI_MODEL", "gpt-4.1-mini")
        self.telegram_bot_token = getenv("TELEGRAM_BOT_TOKEN", "")
        self.telegram_chat_id = getenv("TELEGRAM_CHAT_ID", "")
        self.news_symbols = [
            symbol.strip().upper()
            for symbol in getenv("NEWS_SYMBOLS", "AAPL,MSFT,NVDA,TSLA").split(",")
            if symbol.strip()
        ]
        self.daily_run_hour = int(getenv("DAILY_RUN_HOUR", "9"))
        self.daily_run_minute = int(getenv("DAILY_RUN_MINUTE", "0"))


@lru_cache
def get_settings() -> Settings:
    return Settings()
