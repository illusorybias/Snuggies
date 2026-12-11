# Snuggies — WoW: Forever (`1.60.1` / `Interface 16001`) — `v1.0.7`

**Snuggies** is a lightweight, 100% free, Blizzard TOS-compliant World of Warcraft: Forever (`Interface 16001`) addon by **IllusoryBias** for managing Cozy Sleeping Bag & campfire invites with Mode A zero-popup camp automation, 4,500 unique WoW: Forever jokes, and peer-synced **Horde & Alliance Snuggies Leaderboards**.

## Features

- **Campfire & Sleeping Bag Detection**: Automatically tracks your **Cozy Fire** aura, **Tent XP%**, **Cozy Sleeping Bag** `Well-Rested` buff stacks (`0–3`) and remaining duration, bag casts (`Unroll Bag` / Item `211527`), and bag ownership/cooldown.
- **Raid Warning Milestones (`60m → 16m`) & Final-15m Clickable Toast (`FU-089`)**: Zero popup spam above `15m` — fires native client-side Raid Warnings at `60m`, `45m`, and `30m` showing Host Ready vs. Ask Mode, and surfaces the clickable `[Host a Snuggie!] / [Ask Instead (/s)] / [Snooze 15m]` toast only in the final `15` minutes.
- **Auto Host vs. Ask Mode (`211527` Cooldown Sync)**: Automatically switches to **Host Mode** (enabling whisper auto-invite) when your Cozy Sleeping Bag (`211527`) is owned and off cooldown, locks Host Mode ON while your bag is actively down or you are hosting a camp, and automatically flips back to **Ask Mode** once your bag is on cooldown and camp finishes.
- **Persistent Host Invite Toast (`1/5 → 4/5`) + Timed Nudges (`30s / 90s / 150s`)**: Stays visible across `1/5 → 2/5 → 3/5 → 4/5` joins with live count updates until `5/5` full, explicit dismissal (`X` / `[Snooze 15m]`), or death (`ERR-045`), pre-loading fresh shouts from **1,000 unique Host Invite `/s` lines** and softly pulsing the hardware-safe button at `30s`, `90s`, and `150s`.
- **User-Selectable Chat Channels (`Party` / `General Zone` / `Say`)**: Choose independently where **Points & Stack Jokes** (default: **Party `/p`** auto-send) and **Ask / Host / Thanks / Farewell Shouts** (default: **Say `/s`**) go via the Settings tab or `/snuggies channel`. Dynamically detects your zone's General channel (`/<id>`) via `GetChannelList()` with graceful `/s` fallback and strict 1-click hardware-safe `SecureActionButtonTemplate` compliance outdoors.
- **Automated `/party` Joke Cadence (Full `0–180s` & Refresh `0–60s`)**: Automatically posts 1 unique joke in `/p` (zero popups!) on Stack `1/3`, `2/3`, and `3/3`, plus `15s` and `45s` jokes during `3/3` Refresh Camps (`< 115m`), cancelling pending timers immediately if you leave early — or pops 1-click hardware-safe General/Say toasts when those channels are selected.
- **Mode A — Zero-Popup Auto Guest Checkout (`autoLeaveWhenRested`)**: On `3/3` or `60s` refresh completion, Guests automatically post a `/p` farewell joke, wait `1.75s`, leave the camp party via `C_PartyInfo.LeaveParty()`, and get a crisp Raid Warning cue (`"Tap Space/W to stand & roll!"`). **Hard `FU-084` Host Guard**: Hosts post a `HOST_LEAVE_LINES` wrap-up joke + Raid Warning and **NEVER** auto-leave while hosting!
- **4,500 Unique WoW: Forever Jokes + PvP Mismatch Advisory (`FU-084`)**: Non-repeating Fisher-Yates shuffle bags across 8 pools, advisory-only camp party PvP flag mismatch detection (`/snuggies pvp`), and 1-click non-leader Suggest Invite to Group Leader.
- **Peer-Synced Horde & Alliance Leaderboard + Dual Themes + Zero-Conflict WOWEngine Companion**: Switch live between **IllusoryBias Navy & Gold** (`#0A192F` / `#F5A623`) and **Standard WoW In-Game** theme — shares a single `_G.SnuggiesLoaded` instance seamlessly when installed alongside **[WOWEngine](https://www.curseforge.com/wow/addons/wowengine)**.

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

- `/snuggies` or `/snug` — Open Leaderboard, Stats Graph & Settings
- `/snuggies channel [party|general|say]` — Show or set Snuggies chat channel (or granularly: `/snuggies channel points <mode>` & `/snuggies channel shouts <mode>`)
- `/snuggies toggle` | `on` | `off` — Toggle Host Auto-Invite Mode manually
- `/snuggies autoleave` — Toggle Mode A Guest Auto-Leave when Well-Rested (default ON; Hosts never auto-leave)
- `/snuggies automode` — Toggle Auto Host/Ask switching from Cozy Sleeping Bag (`211527`) cooldown
- `/snuggies raidwarn` — Toggle native Raid Warning alerts (`60m/45m/30m`, Host nudges & stand cues)
- `/snuggies ask` — Open 1-click Secure `/s` Ask toast outdoors (or say directly inside instances)
- `/snuggies down` — Arm 5-minute Sleeping Bag Host Mode
- `/snuggies joke [1|2|3|ask|thanks|leave|hostleave|hostinvite]` — Inspect counts or preview any of the 4,500 joke lines
- `/snuggies suggest <PlayerName>` — Ask your party leader in `/p` to invite a nearby camper
- `/snuggies buffs` | `pvp` — Inspect detected Campfire/Tent/Sleeping Bag buffs or check camp PvP flag parity
- `/snuggies status` — Print current version, Host/AutoMode/AutoLeave/RaidWarn flags, buff status, and top faction leaders
- `/snuggies theme` — Toggle IllusoryBias Navy & Gold vs. Standard WoW theme
- `/snuggies demo` — Preview the refresh toast (`demo host` / `demo ask`)
- `/snuggies testphrase <message>` — Test how the natural-language cuddle/bag/buff classifier evaluates any chat line

## CurseForge Project

- **CurseForge Project ID**: `1854001` (`https://www.curseforge.com/wow/addons/snuggies`)
- **Automated Publishing**: Tagged releases (`v*`) build and publish automatically via `.github/workflows/release.yml` (`BigWigsMods/packager@v2`).

*Built exclusively for World of Warcraft: Forever (`1.60.1` / `Interface 16001`). 100% free, zero paywalls, zero runtime HTTP, zero automation of protected Blizzard actions.*
