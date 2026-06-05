from contextlib import asynccontextmanager

from apscheduler.schedulers.background import BackgroundScheduler
from fastapi import FastAPI

from app.config import get_settings
from app.jobs.daily_digest import build_and_send_digest


settings = get_settings()
scheduler = BackgroundScheduler(timezone="Europe/Bucharest")


@asynccontextmanager
async def lifespan(app: FastAPI):
    scheduler.add_job(
        build_and_send_digest,
        "cron",
        hour=settings.daily_run_hour,
        minute=settings.daily_run_minute,
        id="daily_digest",
        replace_existing=True,
    )
    scheduler.start()
    yield
    scheduler.shutdown(wait=False)


app = FastAPI(
    title="Finance News Telegram Bot",
    description="Collects finance headlines, checks recent stock movement, and sends a Telegram digest.",
    version="1.0.0",
    lifespan=lifespan,
)


@app.get("/")
def root() -> dict[str, str]:
    return {"message": "Finance News Telegram Bot is running"}


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/run-daily")
def run_daily() -> dict[str, str]:
    build_and_send_digest()
    return {"status": "daily digest sent"}

