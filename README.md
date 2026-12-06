# Snuggies — WoW: Forever (`1.60.1` / `Interface 16001`)

**Snuggies** is a lightweight, 100% free, Blizzard TOS-compliant World of Warcraft: Forever (`Interface 16001`) addon by **IllusoryBias** for managing Cozy Sleeping Bag & campfire invites with style, humor, and peer-synced **Horde & Alliance Snuggies Leaderboards**.

## Features

- **Campfire & Sleeping Bag Detection**: Automatically tracks your **Cozy Fire** aura, **Cozy Sleeping Bag** `Well-Rested` buff stacks (`0–3`) and remaining duration, bag casts (`Unroll Bag` / Item `211527`), and bag ownership.
- **Humorous Refresh Toasts (Persistent & Hardware-Compliant)**: Stays silent when you have `3/3` stacks + Bonus XP buff (or `>= 60m` remaining), and pops a movable toast when missing, partial (`<3`), or `<60m` without Bonus XP — with a 1-click `SecureActionButtonTemplate` **`Ask for Snuggies (/s)`** button that stays open with `(Sent #N)` feedback until dismissed, covered, or invited.
- **Smart Host Auto-Invite + Natural-Language Request Classifier**: When Host Mode is ON (via `/snuggies toggle`, `/snuggies down`, or automatically for 5 minutes when you drop your Cozy Sleeping Bag), automatically invites players asking for snuggies, cuddles, sleeping bag, tent, campfire, or rested XP buff (with false-positive guards against WTB/WTS/LFM dungeon spam and an optional strict `"snuggies"`-only redirect toggle), as long as you have open party slots, are solo/leader, out of combat, and not listed in LFG/Group Finder.
- **Instant Whisper Reply + Group/In-Bag Suggest Mode**: Auto-whispers `"Join me for some snuggies!!!"` on invite (100% open-world Blizzard API compliant), shows a live `(N/5)` 1-click Host Invite toast for leaders, and offers a 1-click **Suggest Invite to Leader** button for non-leaders inside a bag.
- **Playful Derivative Redirect (Optional Strict Mode)**: When strict `"snuggies"`-only mode is enabled and someone asks for `"sleeping bag"`, `"bag inv"`, `"cozy bag"`, or `"camp inv"` without saying `"snuggies"`, whispers `"Ask for snuggies if you want an invite! ;)"` with a strict 5-minute per-player anti-spam cooldown and multi-host jitter deduplication.
- **3/3 Stack Turnover Helper**: Friendly toast when guests reach 3/3 Sleeping Bag stacks so busy camps rotate smoothly.
- **Peer-Synced Horde & Alliance Leaderboard + Stats Graph**: Pure-Lua visual stats graph + Horde, Alliance, and Combined leaderboards synced in real time via `C_ChatInfo.SendAddonMessage` (`PARTY`, `GUILD`, `WHISPER`, and optional `SnuggiesNet` channel).
- **Dual Visual Themes & Zero-Conflict WOWEngine Companion**: Switch live between **IllusoryBias Navy & Gold** (`#0A192F` / `#F5A623`) and **Standard WoW In-Game** theme — shares a single `_G.SnuggiesLoaded` instance seamlessly when installed alongside **[WOWEngine](https://www.curseforge.com/wow/addons/wowengine)**.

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
- `/snuggies ask` — Say `"Looking for a snuggies invite!"` in `/s` (opens 1-click Secure toast outdoors)
- `/snuggies down` — Arm 5-minute Sleeping Bag Host Mode
- `/snuggies status` — Print current version, mode, buff/InBag/BonusXP status, and top faction leaders
- `/snuggies theme` — Toggle IllusoryBias Navy & Gold vs. Standard WoW theme
- `/snuggies demo` — Preview the humorous refresh toast
- `/snuggies testphrase <message>` — Test how the natural-language cuddle/bag/buff classifier evaluates any chat line

## CurseForge Project

- **CurseForge Project ID**: `1854001` (`https://www.curseforge.com/wow/addons/snuggies`)
- **Automated Publishing**: Tagged releases (`v*`) build and publish automatically via `.github/workflows/release.yml` (`BigWigsMods/packager@v2`).

*Built exclusively for World of Warcraft: Forever (`1.60.1` / `Interface 16001`). 100% free, zero paywalls, zero runtime HTTP, zero automation of protected Blizzard actions.*
