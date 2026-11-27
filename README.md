# Price Watcher Bot

Telegram bot that tracks product prices.
Pet project for learning DevOps: Docker, CI/CD, Ansible, monitoring.

## Run locally

    docker build -t price-bot .
    docker run --env-file .env price-bot

Create `.env` with `BOT_TOKEN=<your token from @BotFather>`.