import os
import requests
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

TOKEN = os.environ["BOT_TOKEN"]
API_URL = "https://api.coingecko.com/api/v3/simple/price"


def get_price(coin: str) -> float:
    r = requests.get(API_URL, params={"ids": coin, "vs_currencies": "usd"}, timeout=10)
    r.raise_for_status()
    return r.json()[coin]["usd"]


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Привет! Я трекер цен. Попробуй: /price bitcoin")


async def price(update: Update, context: ContextTypes.DEFAULT_TYPE):
    coin = context.args[0].lower() if context.args else "bitcoin"
    try:
        value = get_price(coin)
    except Exception:
        await update.message.reply_text("Не удалось получить цену. Проверь название монеты.")
        return
    await update.message.reply_text(f"{coin}: ${value}")


def main():
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("price", price))
    app.run_polling()


if __name__ == "__main__":
    main()