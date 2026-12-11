# RandomGodBot — self-hosted copy

This repository contains a self-hosted copy based on the public RandomGodBot source by **RisenSky**.

- Original repository: https://github.com/RisenSky/RandomGodBot
- Original project bot: https://t.me/RandomGodBot
- Source version: public code snapshot (May 2024); it may differ from the live production bot.

## Stack
Python, pyTelegramBotAPI, SQLAlchemy.

## Setup
1. Create a Telegram bot with [@BotFather](https://t.me/BotFather).
2. Create a PostgreSQL database (or another SQLAlchemy-compatible database).
3. Configure these environment variables in your hosting panel:
   - `BOT_TOKEN` — token from BotFather.
   - `DATABASE_URL` — SQLAlchemy connection URL.
   - `CHANNEL` — channel setting used by the project.
4. Install dependencies from `requirements.txt`.
5. Run `python main.py`.

Do not commit bot tokens, database passwords, or other secrets. Credentials are read from environment variables.

## Attribution
Original source: RisenSky / RandomGodBot. This repository is an independently hosted copy; the upstream project and its production service are not affiliated with this deployment.
