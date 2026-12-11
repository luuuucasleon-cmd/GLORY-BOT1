#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""MATRIX - OWNER SAKIN | Telegram Mini App bot + web panel.  Entry point: python main.py"""
import asyncio
import importlib
import os
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))


def load_env(path):
    """Minimal .env loader (KEY=VALUE per line). Real environment variables win."""
    if not os.path.isfile(path):
        return
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            k, v = line.split("=", 1)
            k, v = k.strip(), v.strip().strip('"').strip("'")
            if k and v and k not in os.environ:
                os.environ[k] = v


# Order matters: real environment variables (Railway Variables) win over files,
# then .env, then config.env (the file where you paste the token by hand).
load_env(os.path.join(ROOT, ".env"))
load_env(os.path.join(ROOT, "config.env"))

# Railway: if a Volume is attached, keep all data files (users, accounts, teams...) on it
# so they survive redeploys. Without a Volume the data lives next to the code and is lost on redeploy.
_volume = (os.environ.get("RAILWAY_VOLUME_MOUNT_PATH") or "").strip()
if _volume and os.path.isdir(_volume):
    os.environ.setdefault("MATRIX_HOME", _volume)
os.environ.setdefault("MATRIX_HOME", ROOT)
for sub in ("webapp", "bot", "core", "proto"):
    sys.path.insert(0, os.path.join(ROOT, sub))

PARTS = ["REIFF_pb2", "REITeam_pb2", "thunderFF_pb2", "StartMatch_pb2", "reqClan_pb2", "infoClan_pb2",
         "message_ids", "guest_generator", "br_engine", "telegram_bot", "app"]


def warn_defaults():
    if not (os.environ.get("TELEGRAM_BOT_TOKEN") or os.environ.get("BOT_TOKEN")):
        print("[!] TELEGRAM_BOT_TOKEN is empty - the Telegram bot will NOT start (web panel still runs).")
    if not os.environ.get("OWNER_PASSWORD") or not os.environ.get("ADMIN_PASSWORD"):
        print("[!] OWNER_PASSWORD / ADMIN_PASSWORD not set - the public default passwords from the README are active. "
              "Set both in Railway Variables or config.env before sharing the link.")


def main(argv):
    if "--check" in argv:
        for name in PARTS:
            importlib.import_module(name)
            print("ok  " + name)
        return 0
    warn_defaults()
    import app
    try:
        asyncio.run(app.main())
    except KeyboardInterrupt:
        pass
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
