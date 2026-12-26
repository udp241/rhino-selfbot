from __future__ import annotations

import os
import sys


RESET = "\x1b[0m"
BOLD = "\x1b[1m"
DIM = "\x1b[2m"

CYAN = "\x1b[38;5;51m"
CYAN_DIM = "\x1b[38;5;37m"

GREEN = "\x1b[38;5;120m"
RED = "\x1b[38;5;203m"
YELLOW = "\x1b[38;5;221m"
GREY = "\x1b[38;5;245m"
WHITE = "\x1b[38;5;255m"

VERSION = "1.0.0"
COPYRIGHT = "Copyright (c) 2026 @rhino241"


def enable_ansi_on_windows() -> None:
    if os.name != "nt":
        return
    try:
        import ctypes
        kernel32 = ctypes.windll.kernel32
        # ENABLE_VIRTUAL_TERMINAL_PROCESSING = 0x0004
        for handle_id in (-11, -12):
            handle = kernel32.GetStdHandle(handle_id)
            mode = ctypes.c_uint32()
            if kernel32.GetConsoleMode(handle, ctypes.byref(mode)):
                kernel32.SetConsoleMode(handle, mode.value | 0x0004)
    except Exception:
        pass


def set_title(title: str = "Rhino is a God") -> None:
    if os.name == "nt":
        try:
            os.system(f'title {title}')
        except Exception:
            pass
    else:
        sys.stdout.write(f"\x1b]0;{title}\x07")
        sys.stdout.flush()


_BANNER_ART = r"""
   ____  _     _              ____       _  __ _           _
  |  _ \| |__ (_)_ __   ___  / ___|  ___| |/ _| |__   ___ | |_
  | |_) | '_ \| | '_ \ / _ \ \___ \ / _ \ | |_| '_ \ / _ \| __|
  |  _ <| | | | | | | | (_) | ___) |  __/ |  _| |_) | (_) | |_
  |_| \_\_| |_|_|_| |_|\___/ |____/ \___|_|_| |_.__/ \___/ \__|
"""


def banner() -> str:
    border = f"{CYAN}{'*' * 66}{RESET}"
    title_line = f"{CYAN}*{RESET}{CYAN_DIM}{_BANNER_ART}{RESET}"
    info_lines = [
        f"{CYAN}*{RESET}  {WHITE}Rhino Selfbot{RESET} {GREY}v{VERSION}{RESET}",
        f"{CYAN}*{RESET}  {GREY}{COPYRIGHT}{RESET}",
        f"{CYAN}*{RESET}  {GREY}discord.gg/icmp{RESET}",
    ]
    return "\n".join([border, title_line] + info_lines + [border])


ASTERISK = f"{CYAN}*{RESET}"

def info(msg: str) -> None:
    print(f"{ASTERISK} {msg}")

def success(msg: str) -> None:
    print(f"{GREEN}+{RESET} {msg}")

def warn(msg: str) -> None:
    print(f"{YELLOW}!{RESET} {msg}")

def error(msg: str) -> None:
    print(f"{RED}-{RESET} {msg}")

def hit(msg: str = "That Bitch Got Hit!!") -> None:
    print(f"{RED}-{RESET} {msg}")

def prompt() -> str:
    return f"{CYAN}>{RESET} "


def text_embed(title: str | None = None, description: str | None = None,
               fields: list[tuple[str, str]] | None = None,
               footer: str | None = None) -> str:
    parts: list[str] = []
    if title:
        parts.append(f"**{title}**")
    if description:
        parts.append(description)
    if fields:
        for name, value in fields:
            parts.append(f"> **{name}:** {value}")
    if footer:
        parts.append(f"-# {footer}")
    return "\n".join(parts)
