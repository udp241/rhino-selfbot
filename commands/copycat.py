from __future__ import annotations

import asyncio
import time
from typing import TYPE_CHECKING

import discord

from .db import kv_get, kv_set
from utils.branding import info, success, error, GREY, WHITE, RESET

if TYPE_CHECKING:
    from .handler import CommandHandler


_KEY = "copycat_users"
_COOLDOWN_SECONDS = 1.0
_last_reply_at: dict[int, float] = {}


def _load_targets() -> set[int]:
    raw = kv_get(_KEY, "") or ""
    out = set()
    for part in raw.split(","):
        part = part.strip()
        if part.isdigit():
            out.add(int(part))
    return out


def _save_targets(targets: set[int]) -> None:
    kv_set(_KEY, ",".join(str(t) for t in sorted(targets)))


async def copycat_cmd(handler: "CommandHandler", args: list[str]) -> None:
    if not args:
        raise ValueError("usage: /copycat <on|off|list> [user_id]")

    sub = args[0].lower()
    targets = _load_targets()

    if sub == "list":
        if not targets:
            info("(copycat targets: none)")
            return
        info(f"copycat targets ({len(targets)}):")
        for t in sorted(targets):
            print(f"  {WHITE}{t}{RESET}")
        return

    if sub == "on":
        if len(args) < 2:
            raise ValueError("usage: /copycat on <user_id>")
        uid = int(args[1])
        targets.add(uid)
        _save_targets(targets)
        success(f"copying user {uid}")
        return

    if sub == "off":
        if len(args) < 2:
            _save_targets(set())
            success("copycat: stopped copying everyone")
            return
        uid = int(args[1])
        if uid in targets:
            targets.remove(uid)
            _save_targets(targets)
            success(f"stopped copying {uid}")
        else:
            error(f"{uid} wasn't in the copycat list")
        return

    raise ValueError(f"unknown copycat subcommand: {sub}")


async def maybe_mirror(client: discord.Client, message: discord.Message) -> None:
    if message.author.id == client.user.id:
        return
    if message.author.bot:
        return

    targets = _load_targets()
    if not targets or message.author.id not in targets:
        return

    now = time.time()
    last = _last_reply_at.get(message.channel.id, 0)
    if now - last < _COOLDOWN_SECONDS:
        return
    _last_reply_at[message.channel.id] = now

    content = message.content or ""
    if not content:
        return

    await asyncio.sleep(0.4 + (hash(content) % 30) / 100.0)

    try:
        await message.channel.send(content)
    except discord.HTTPException:
        _last_reply_at.pop(message.channel.id, None)
