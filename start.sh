#!/data/data/com.termux/files/usr/bin/bash
# MATRIX - OWNER SAKIN | one-command Termux starter: bash start.sh
cd "$(dirname "$0")" || exit 1
PORT="${PORT:-20000}"

echo "[1/5] Installing packages (first run takes a few minutes)..."
pkg install -y python clang make libffi openssl cloudflared || { echo "pkg install failed"; exit 1; }
export AIOHTTP_NO_EXTENSIONS=1 MULTIDICT_NO_EXTENSIONS=1 YARL_NO_EXTENSIONS=1 FROZENLIST_NO_EXTENSIONS=1
pip install -r requirements.txt || { echo "pip install failed"; exit 1; }

[ -f .env ] || cp .env.example .env
if ! grep -q '^TELEGRAM_BOT_TOKEN=.\+' .env; then
  printf "[2/5] Paste your bot token from @BotFather: "
  read -r TOKEN
  sed -i '/^TELEGRAM_BOT_TOKEN=/d' .env
  echo "TELEGRAM_BOT_TOKEN=$TOKEN" >> .env
fi

echo "[3/5] Checking the code..."
python main.py --check > /dev/null || { echo "check failed, run: python main.py --check"; exit 1; }

echo "[4/5] Starting https tunnel..."
pkill -f "cloudflared tunnel" 2>/dev/null
pkill -f "python main.py" 2>/dev/null
sleep 1
termux-wake-lock 2>/dev/null
cloudflared tunnel --url "http://localhost:$PORT" > tunnel.log 2>&1 &
URL=""
for i in $(seq 1 45); do
  URL=$(grep -o 'https://[a-z0-9-]*\.trycloudflare\.com' tunnel.log | head -n1)
  [ -n "$URL" ] && break
  sleep 1
done
[ -n "$URL" ] || { echo "No tunnel link. See tunnel.log"; exit 1; }
sed -i '/^WEBAPP_URL=/d' .env
echo "WEBAPP_URL=$URL" >> .env
echo "Tunnel: $URL"

echo "[5/5] Starting MATRIX bot. Open your bot in Telegram and send /start"
python main.py
