# MATRIX - OWNER SAKIN

Telegram Mini App bot + web panel.

```
main.py              entry point (python main.py)
bot/telegram_bot.py  Telegram bot (/start, /panel, /help) + Mini App login verification
webapp/app.py        web server (aiohttp) and API
webapp/templates/    login, dashboard, admin, index pages
webapp/assets/       logo
core/                battle-royale engine, guest generator, message ids
proto/               protobuf modules
```

## Easy start (Termux)
```
cd matrix-bot
bash start.sh
```
It installs everything, asks for the bot token once, opens an https tunnel and starts the bot.

## Railway + GitHub (step by step, Bangla)
See `BANGLA_GUIDE.md`. Short version: push to a **private** GitHub repo, Railway -> Deploy from GitHub, Generate Domain,
set `TELEGRAM_BOT_TOKEN`, `OWNER_PASSWORD`, `ADMIN_PASSWORD`, add a Volume at `/data`.
Token can also be pasted into `config.env` (private repo only). Railway Variables override the file.

## Setup
1. Create a bot with @BotFather and copy the token.
2. Deploy somewhere with a public **https** URL (Render, Railway, VPS + reverse proxy).
3. `pip install -r requirements.txt`
4. Copy `.env.example` to `.env` and fill it in (or set the same environment variables):
   - `TELEGRAM_BOT_TOKEN`, `WEBAPP_URL` (https), optional `TELEGRAM_CONTACT_URL`
   - `OWNER_PASSWORD`, `ADMIN_PASSWORD` (defaults: `ownersakin26` / `Admin26` - change them)
5. `python main.py`  (`python main.py --check` only imports every part)
6. Open the bot, send `/start`, tap **Open Panel**. Telegram users are signed in automatically as `tg_<id>`;
   username/password login still works in a browser.

Data files (users.json, accounts.json, teams/ ...) are created in the project root.
