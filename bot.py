# -*- coding: utf-8 -*-
"""Discord client and run loop."""
import asyncio
import os
import sys

import discord
import keyboard
from colorama import Fore as C

import nuke
import ui


_intents = discord.Intents.default()
_intents.guilds = True
_intents.members = True
_intents.messages = True


def run_bot(cfg):
    token = cfg["token"].strip()
    client = discord.Client(intents=_intents)

    def _hotkey(ev):
        if ev.name == "f1":
            print(f"{C.YELLOW} [+] Restarting...")
            os.execl(sys.executable, sys.executable, *sys.argv)

    keyboard.on_press(_hotkey)

    @client.event
    async def on_ready():
        print(f"{C.GREEN}                                  [+] Logged in as {client.user}\n")
        gid = await ui.prompt_guild_id()
        await nuke.run_full_nuke(
            gid,
            cfg["channel_name"],
            cfg["new_server_name"],
            client,
            cfg["message"],
            cfg["change_notification"],
            cfg["add_admin"],
            cfg["category_amount"],
            cfg["channels_per_category"],
            cfg["voice_channel_amount"],
        )

    async def _run():
        await client.start(token)

    asyncio.run(_run())
