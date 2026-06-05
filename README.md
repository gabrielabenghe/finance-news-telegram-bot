# Finance News Telegram Bot

A small Python + FastAPI project that collects financial news headlines, compares them with recent stock price movement, asks OpenAI for a short summary, and sends the result to Telegram.

This is an educational project for learning APIs, backend basics, automation, GitHub Actions, and environment secrets. It is not financial advice.

## What This Project Does

1. Reads a list of stock symbols, for example `AAPL,MSFT,NVDA`.
2. Downloads recent finance headlines from Yahoo Finance RSS.
3. Checks the latest stock price movement using Yahoo Finance market data.
4. Uses OpenAI to turn the raw information into a short daily digest.
5. Sends the message to your Telegram chat.

## Explain Like I Am 5

Think of the project like a small robot assistant:

- A **backend** is the hidden part of an app that does the work. Here, the backend collects news and sends messages.
- An **API** is a way for apps to talk to each other. This app talks to OpenAI, Telegram, and Yahoo Finance.
- An **API key** is like a secret password that lets your app use another service.
- A **`.env` file** is a local file where you keep secret keys on your computer.
- **Git** saves versions of your project.
- **GitHub** stores your project online.
- **GitHub Secrets** are secret keys saved in GitHub so your code can run online without exposing passwords.
- **GitHub Actions** can run your bot every day automatically.

## Install Tools First

You said you are using VS Code and do not have Python extensions yet.

Install:

1. Python from <https://www.python.org/downloads/>
   - During install, tick **Add Python to PATH**.
2. Git for Windows from <https://git-scm.com/download/win>
3. VS Code Python extension:
   - Open VS Code.
   - Click Extensions on the left.
   - Search `Python`.
   - Install the Microsoft Python extension.

After installing, close and reopen VS Code.

## Local Setup

Open this folder in VS Code:

```powershell
cd "C:\proiect personal\finance-news-telegram-bot"
```

Create a virtual environment:

```powershell
python -m venv .venv
```

Activate it:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```powershell
pip install -r requirements.txt
```

Create your local secret file:

```powershell
copy .env.example .env
```

Then edit `.env` and replace the placeholder values.

## Where To Get API Keys

### OpenAI API Key

1. Go to <https://platform.openai.com/api-keys>
2. Create an API key.
3. Put it in `.env` as `OPENAI_API_KEY=...`
4. Keep `OPENAI_MODEL=gpt-4.1-mini` unless you want to choose another model later.

### Telegram Bot Token

1. Open Telegram.
2. Search for `@BotFather`.
3. Send `/newbot`.
4. Follow the instructions.
5. Copy the bot token into `.env` as `TELEGRAM_BOT_TOKEN=...`

### Telegram Chat ID

1. Send a message to your new bot in Telegram.
2. Open this URL in your browser, replacing the token:

```text
https://api.telegram.org/botYOUR_BOT_TOKEN/getUpdates
```

3. Find `"chat":{"id":...}`.
4. Copy that number into `.env` as `TELEGRAM_CHAT_ID=...`

## Run The Bot Once

```powershell
python -m app.jobs.daily_digest
```

If everything is correct, you should receive a Telegram message.

## Run The FastAPI Backend

Recommended in VS Code:

```powershell
.\start-server.ps1
```

Keep that terminal open while you use the app.

Or run Uvicorn directly:

```powershell
uvicorn app.main:app --reload
```

Open:

```text
http://127.0.0.1:8000
```

Useful endpoints:

- `GET /health`
- `POST /run-daily`

## GitHub Secrets

When you upload this repo to GitHub, add these repository secrets:

- `OPENAI_API_KEY`
- `TELEGRAM_BOT_TOKEN`
- `TELEGRAM_CHAT_ID`
- `NEWS_SYMBOLS`

Go to:

```text
GitHub repo -> Settings -> Secrets and variables -> Actions -> New repository secret
```

The workflow in `.github/workflows/daily-digest.yml` will run the bot every morning.

## Git And GitHub

This folder has already been initialized as a local Git repository and committed on the `main` branch.

To check it:

```powershell
cd "C:\proiect personal\finance-news-telegram-bot"
git status
```

To upload it to GitHub for the first time:

1. Create a new empty repository on <https://github.com/new>
2. Copy the commands GitHub shows for pushing an existing repository.
3. They will look similar to this:

```powershell
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/finance-news-telegram-bot.git
git push -u origin main
```

## Project Structure

```text
app/
  config.py              Reads settings from environment variables
  main.py                FastAPI backend
  jobs/daily_digest.py   Command that runs the daily digest
  services/              Small modules for news, prices, OpenAI, Telegram
.github/workflows/      GitHub Actions automation
```
