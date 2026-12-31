# rhino-selfbot

CLI and chat-prefix Discord selfbot for Windows and Linux, built on [discord.py-self](https://github.com/dolfies/discord.py-self). Run commands from the terminal or in any channel with `$`.

## install

Python 3.10+.

```
python -m venv .venv
.venv\Scripts\activate          # windows
# source .venv/bin/activate     # linux/mac
pip install -r requirements.txt
```

Create `config.json` next to `main.py`:

```json
{
  "token": "your_token_here",
  "prefix": "$",
  "openweather_key": "",
  "bitly_key": "",
  "cuttly_key": ""
}
```

## run

```
python main.py
```

You'll see your servers and a `>` prompt. Type `help` for the command list, or `$help` in any channel.

## basics

- `servers` / `s`: list guilds
- `channels <gid>`: list channels
- `enter <gid>`: select current server
- `watch <ch_id>`: live-print messages in a channel
- `qs <ch_id> <msg...>`: quick send

Most channel commands take `<ch_id>` as their first arg from the CLI so you don't have to enter the server first. From Discord with `$`, the current channel is used automatically (e.g. `$spam 5 hi`).

## commands

150+ commands grouped under `help`:

- info: `whois`, `profile`, `tokeninfo`, `weather`, `geoip`, `mac`, `btc`/`eth`, `shorten` (tinyurl/bitly/cuttly), `qr`, `joke`, `advice`
- message ops: `clear` (deletes your messages in DMs/groups/guilds), `archive`, `qs`, `qdel`, `typing`, `snipe`, `editall`, `hidemention`
- dm ops: `closedm` (with `bots` filter), `groupleaver`
- personal: `note`, `bm`, `remind`, `sched`, `copycat`, `dnote`, `mentions` (with `notify`), `avatars`
- presence: `status` cycler, `afk` auto-reply, `game`/`stream`, `rpc`, `btcstream`
- self-edit: `bio`, `pfp`, `banner`, `globalname`, `hypesquad`, `cyclenick`, `nick`, `color`, `av`, `reverseav`
- server admin: `kick`, `ban`, `unban`, `roleinfo`, `serverinfo`, `guildicon`/`guildbanner`, `guildrename`, `fetchmembers`, `delwebhook`, `delroles`/`delchannels`/`massunban` (need `--confirm`), `rainbow`, `copyguild`, `backup save/load/list`
- memes and gifs: `swat`, `fry`, `tweet`, `dick`, `howgay`, `slot`, `8ball`, `minesweeper`, `cat`/`dog`/`fox`, `tokengrab`, `fakeipban`, `fakenitro`, `mashmembers`, `hug`/`pat`/`kiss`/`slap`/`smug`/`tickle`/`feed`
- text fx: `clearchat`, `flood`, `lmgtfy`, `ascii`, `hastebin`, `encode`/`decode`, `leet`, `devowel`, `reverse`, `bold`, `spoiler`, `invis`, `everyonelink`, `junknick`, `fakeaddress`, `mashnames`
- bumping: `bump` (Disboard slash command) and `autobump`

## notes

Bulk actions pace themselves (~0.6 to 1.1s per op) and honor 429 retry-after headers.

Selfbot voice can throw 4016 on modern Discord because of the DAVE rollout. `rejoin` retries every 5 minutes while enabled.

`delroles`, `delchannels`, and `massunban` require `--confirm` on the same line. `dmall` only messages your friends list, not guild members. Chat triggers delete themselves first before running the command.

## optional API keys

`weather` uses `openweather_key` (openweathermap.org), `bitly` uses `bitly_key`, and `cuttly` uses `cuttly_key`. Everything else works without keys.

Discord: https://discord.gg/icmp
Telegram: https://t.me/ncahq
