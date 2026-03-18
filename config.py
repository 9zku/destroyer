# -*- coding: utf-8 -*-
"""Config path, constants, and config loading."""
import json
import sys
from pathlib import Path

from colorama import Fore as C

CONFIG_PATH = Path("config.json")
WINDOW_TITLE = "Net Nuker"


def load_config():
    """Load config.json; must contain token, message, channel_name, new_server_name."""
    if not CONFIG_PATH.exists():
        print(f"{C.RED} [!] config.json not found.")
        sys.exit(1)
    try:
        cfg = json.loads(CONFIG_PATH.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        print(f"{C.RED} [!] Invalid JSON in config.json: {e}")
        sys.exit(1)
    for key in ("token", "message", "channel_name", "new_server_name"):
        if key not in cfg or not str(cfg[key]).strip():
            print(f"{C.RED} [!] config.json must contain: {key!r}")
            sys.exit(1)
    cfg.setdefault("change_notification", False)
    cfg.setdefault("add_admin", False)
    cfg.setdefault("category_amount", 5)
    cfg.setdefault("channels_per_category", 50)
    cfg.setdefault("voice_channel_amount", 2)
    return cfg
