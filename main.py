# -*- coding: utf-8 -*-
"""Net Nuker — entry point."""
import config
import ui
import bot


if __name__ == "__main__":
    from config import WINDOW_TITLE
    import os
    os.system(f"title {WINDOW_TITLE}")
    ui.clear_console()
    cfg = config.load_config()
    ui.show_banner()
    bot.run_bot(cfg)
