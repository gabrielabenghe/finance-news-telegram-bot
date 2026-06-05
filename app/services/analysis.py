from openai import OpenAI

from app.config import get_settings


def create_market_digest(headlines: list[dict], movements: list[dict]) -> str:
    settings = get_settings()
    fallback = _fallback_digest(headlines, movements)

    if not settings.openai_api_key:
        return fallback

    client = OpenAI(api_key=settings.openai_api_key)
    prompt = _build_prompt(headlines, movements)

    response = client.chat.completions.create(
        model=settings.openai_model,
        messages=[
            {
                "role": "system",
                "content": (
                    "You write concise educational market digests. "
                    "Do not give financial advice or tell the user to buy or sell."
                ),
            },
            {"role": "user", "content": prompt},
        ],
        temperature=0.2,
        max_tokens=600,
    )
    return response.choices[0].message.content or fallback


def _build_prompt(headlines: list[dict], movements: list[dict]) -> str:
    return f"""
Create a short Telegram daily digest from this data.

Include:
- biggest price movers
- repeated news themes
- possible correlations to watch
- a clear disclaimer that this is not financial advice

Headlines:
{headlines}

Price movements:
{movements}
"""


def _fallback_digest(headlines: list[dict], movements: list[dict]) -> str:
    lines = ["Daily finance digest", "", "Recent price movement:"]
    for movement in movements:
        lines.append(
            f"- {movement['symbol']}: {movement['change_percent']:.2f}% "
            f"({movement['previous_close']:.2f} -> {movement['latest_close']:.2f})"
        )

    lines.extend(["", "Latest headlines:"])
    for item in headlines[:8]:
        lines.append(f"- {item['symbol']}: {item['title']} ({item['link']})")

    lines.extend(
        [
            "",
            "Watch for repeated themes, but do not treat this as trading advice.",
            "This is an educational summary, not financial advice.",
        ]
    )
    return "\n".join(lines)
