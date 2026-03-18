# -*- coding: utf-8 -*-
"""Console UI: banner, clear, prompts."""
import os

from colorama import Fore as C


def interpolate_rgb(from_rgb, to_rgb, steps):
    """Build a list of (r,g,b) tuples interpolating from from_rgb to to_rgb."""
    out = []
    for k in range(steps):
        r = int(from_rgb[0] + (to_rgb[0] - from_rgb[0]) * k / max(steps, 1))
        g = int(from_rgb[1] + (to_rgb[1] - from_rgb[1]) * k / max(steps, 1))
        b = int(from_rgb[2] + (to_rgb[2] - from_rgb[2]) * k / max(steps, 1))
        out.append((r, g, b))
    return out


def print_colored_line(text, rgb_list):
    for idx, ch in enumerate(text):
        if idx < len(rgb_list):
            r, g, b = rgb_list[idx]
            print(f"\033[38;2;{r};{g};{b}m{ch}", end="")
    print("\033[0m")


def clear_console():
    os.system("cls" if os.name == "nt" else "clear")


def show_banner():
    banner_text = "   \n"
    from_c = (255, 255, 0)
    to_c = (255, 0, 0)
    stops = interpolate_rgb(from_c, to_c, len(banner_text))
    print_colored_line(banner_text, stops)
    print(C.CYAN + "  ─────────────────────────────────────────")
    print(C.RED + "    @9zku  ·  https://discord.gg/yk3fN7p6DA")
    print(C.CYAN + "  ─────────────────────────────────────────" + C.RESET)


async def prompt_guild_id():
    while True:
        raw = input(f"{C.GREEN} [?] Server ID to nuke:\n #> ")
        if raw.isdigit():
            return int(raw)
        print(f"{C.RED} [!] Server ID must be a number.")
