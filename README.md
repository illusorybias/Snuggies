# Snuggies — WoW: Forever (`1.60.1` / `Interface 16001`)

**Snuggies** is a lightweight, 100% free, Blizzard TOS-compliant World of Warcraft: Forever (`Interface 16001`) addon by **IllusoryBias** for managing Cozy Sleeping Bag & campfire invites with style, humor, and peer-synced **Horde & Alliance Snuggies Leaderboards**.

## Features

- **Campfire & Sleeping Bag Detection**: Automatically tracks your **Cozy Fire** aura, **Cozy Sleeping Bag** buff stacks (`0-3`) and remaining duration, bag casts, and bag ownership.
- **Humorous Refresh Toasts**: When near a campfire with a missing, partial (`<3`), or expiring (`<10m`) Sleeping Bag buff, pops a humorous toast with a 1-click **`Ask for Snuggies (/s)`** button.
- **Smart Host Auto-Invite**: When Host Mode is ON (via `/snuggies toggle`, `/snuggies down`, or automatically for 5 minutes when you drop your Cozy Sleeping Bag), automatically invites players requesting `"snuggies"` if you have open party slots, are solo/leader, out of combat, and not listed in LFG/Group Finder.
- **Instant Whisper Reply + Optional 1-Click `/s` Shout**: Auto-whispers `"Join me for some snuggies!!!"` on invite (100% open-world Blizzard API compliant) and optionally pops a 1-click button to shout it publicly in `/s`.
- **Playful Derivative Redirect**: When someone asks for `"sleeping bag"`, `"bag inv"`, `"cozy bag"`, or `"camp inv"` without saying `"snuggies"`, whispers `"Ask for snuggies if you want an invite! ;)"` with a strict 5-minute per-player anti-spam cooldown and multi-host deduplication.
- **3/3 Stack Turnover Helper**: Friendly toast when guests reach 3/3 Sleeping Bag stacks so busy camps rotate smoothly.
- **Peer-Synced Horde & Alliance Leaderboard + Stats Graph**: Pure-Lua visual stats graph + Horde, Alliance, and Combined leaderboards synced in real time via `C_ChatInfo.SendAddonMessage` (`PARTY`, `GUILD`, `WHISPER`, and optional `SnuggiesNet` channel).
- **Dual Visual Themes**: Switch live between **IllusoryBias Navy & Gold** (`#0A192F` / `#F5A623`) and **Standard WoW In-Game** theme (automatically synced when running with `WOWEngine`).

## 100% TOS-Compliant Macros (Zero `/run` or `/script`)

- **Toggle Host Mode ON/OFF**:
  ```text
  /snuggies toggle
  ```
- **Ask for Snuggies in `/s`**:
  ```text
  /snuggies ask
  ```
- **Drop Sleeping Bag & Arm 5-Minute Host Mode**:
  ```text
  /use Cozy Sleeping Bag
  /snuggies down
  ```
- **Open Leaderboard & Stats Graph**:
  ```text
  /snuggies
  ```

## Slash Commands

- `/snuggies` or `/snug` — Open Leaderboard & Stats Graph
- `/snuggies toggle` | `on` | `off` — Toggle Host Auto-Invite Mode
- `/snuggies ask` — Say `"Looking for a snuggies invite!"` in `/s`
- `/snuggies down` — Arm 5-minute Sleeping Bag Host Mode
- `/snuggies status` — Print current mode, buff status, and top faction leaders
- `/snuggies theme` — Toggle IllusoryBias Navy & Gold vs. Standard WoW theme
- `/snuggies demo` — Preview the humorous refresh toast

## CurseForge Project

- **CurseForge Project ID**: `1854001` (`https://www.curseforge.com/wow/addons/snuggies`)
- **Automated Publishing**: Tagged releases (`v*`) build and publish automatically via `.github/workflows/release.yml` (`BigWigsMods/packager@v2`).

*Built exclusively for World of Warcraft: Forever (`1.60.1` / `Interface 16001`). 100% free, zero paywalls, zero runtime HTTP, zero automation of protected Blizzard actions.*
