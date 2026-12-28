# Snuggies — WoW: Forever (`1.60.1` / `Interface 16001`) — `v1.1.2`

**Snuggies** is a lightweight, 100% free, Blizzard TOS-compliant World of Warcraft: Forever (`Interface 16001`) addon by **IllusoryBias** for earning your Cozy Sleeping Bag (built-in Lv14+ Quest Tracker & cross-continent fastest Boat/Zeppelin arrow), managing campfire & sleeping bag invites with Mode A zero-popup camp automation, 4,500 unique WoW: Forever jokes, and peer-synced **Horde & Alliance Snuggies Leaderboards**.

## Features

- **Automatic Level 60 Prompt Suppression (`v1.1.2`)**: Once you hit **Level 60** (`MAX_PLAYER_LEVEL = 60`), Snuggies automatically suppresses **100%** of automatic campfire/sleeping-bag toasts, expiring-buff Raid Warnings & sound cues, stack/banter chat reminders, bag-cast triggers, `/s` / `/y` / whisper auto-invites, and passive quest-tracker popups (including instant live `59 → 60` `PLAYER_LEVEL_UP` dismissal even mid-combat, and automatic migration for existing `v1.1.1` SavedVariables). Manual `/snuggies` Leaderboard/Stats/Settings access stays 100% available (`OFF (Level 60 Max)`), with a **`"Disable All Prompts at Level 60 (Max Level)"`** checkbox (`ON` by default, or `/snuggies lv60`) in Settings!
- **Automatic Capital City Shutoff (`v1.1.1`, `FU-126`)**: Automatically turns Snuggies **OFF** inside all 8 Horde & Alliance Capital Cities (**Orgrimmar** incl. Cleft of Shadow, **Thunder Bluff**, **Undercity**, **Silvermoon City**, **Stormwind City**, **Ironforge**, **Darnassus**, and **The Exodar**) via `uiMapID` parent-map traversal + exact zone-name matching — hiding/disarming toasts & secure overlays (100% combat-safe), suppressing city chat auto-invites, aura scans & broadcasts, preserving your saved outdoor Host preference, displaying **`OFF (Capital City)`** when viewing `/snuggies` in town, and keeping WoW: Forever dungeons (**City of Dalaran**, **The Drowned City**) and non-capital rested world inns (**Crossroads**, **Goldshire**, **Booty Bay**, **Gadgetzan**, **Razor Hill**, **Brill**) **100% ON**!
- **Rock-Solid `/s` Commands & Combat-Safe Windows (`v1.1.0.03`, `ERR-103` / `ERR-107`)**: The Snuggies Hub and every toast open, close (`X` / `Escape`), and drag freely **in combat** while keeping `UIParent` hardware-secure `/s` overlays synchronously elevated above `SetToplevel` window clicks, synced with both `ActionButtonUseKeyDown = 0` & `1`, capped strictly `<= 255` bytes with `/tm` Purple Diamond macros, protected from `IsResting()` dismissal in world inns, and paired with smart polite `/s` auto-invite matching (`"inv for snuggies pls ty"`).
- **Simple 4-Step Interactive Walkthrough Tutorial (`v1.1.0`, `FU-107`)**: Click **`? Guide`** in the Snuggies Hub header or type `/snuggies guide` (`/snuggies tutorial`) anytime for a friendly, dual-theme (`Standard WoW` + `Modern Dark`) 4-step walkthrough covering Buff Tracking, Hosting + Purple Diamond `{rt3}`, Joining & Tent Calls, and Quick Commands — with smart standalone first-open protection and zero login spam!
- **Bundled Lv14+ Cozy Sleeping Bag Quest Tracker & Cross-Continent Boat/Zeppelin Arrow (`SleepingBagTracker.lua`)**: Don't have Item `211527` yet? Click **`Get Sleeping Bag! (Route)`** in the Snuggies Hub (or **`Get Bag Route`** on Ask toasts, or run `/sleepbag` / `/snuggies quest`) for an auto-advancing 6-step Horde & Alliance quest tracker with a live rotating directional arrow (`0` CPU when hidden), automatic fastest cross-continent Boat/Zeppelin routing (Orgrimmar/Undercity/Grom'gol Zeppelins, Ratchet/Booty Bay, Menethil/Auberdine/Theramore & Rut'theran), and optional TomTom/Map Pin auto-flip on arrival! Once you loot your Cozy Sleeping Bag, the quest tracker automatically retires and hands off seamlessly to Snuggies Host Mode.

- **Campfire & Sleeping Bag Detection**: Automatically tracks your **Cozy Fire** aura, **Tent XP%**, **Cozy Sleeping Bag** `Well-Rested` buff stacks (`0–3`) and remaining duration, bag casts (`Unroll Bag` / Item `211527`), and bag ownership/cooldown.
- **Raid Warning Milestones (`60m → 16m`) & Final-15m Clickable Toast (`FU-089`)**: Zero popup spam above `15m` — fires native client-side Raid Warnings at `60m`, `45m`, and `30m` showing Host Ready vs. Ask Mode, and surfaces the clickable `[Host a Snuggie!] / [Ask Instead (/s)] / [Snooze 15m]` toast only in the final `15` minutes.
- **Auto Host vs. Ask Mode (`211527` Cooldown Sync)**: Automatically switches to **Host Mode** (enabling whisper auto-invite) when your Cozy Sleeping Bag (`211527`) is owned and off cooldown, locks Host Mode ON while your bag is actively down or you are hosting a camp, and automatically flips back to **Ask Mode** once your bag is on cooldown and camp finishes.
- **Host Purple Diamond (`{rt3}`) Auto-Marker**: Automatically places a Purple Diamond (`SetRaidTarget("player", 3)`) over your head while hosting a Cozy Sleeping Bag camp so nearby campers can spot you immediately — automatically clears it (`0`, only when still `3` so raid-leader marks are never wiped!) when you leave the sleeping bag, turn Host Mode OFF, or leave group, and re-applies cleanly if you hop back into a bag while hosting (toggleable in Settings: `"Mark Host with Purple Diamond"`, default ON).
- **Persistent Host Invite Toast (`1/5 → 4/5`) + Timed Nudges (`30s / 90s / 150s`)**: Stays visible across `1/5 → 2/5 → 3/5 → 4/5` joins with live count updates until `5/5` full, explicit dismissal (`X` / `[Snooze 15m]`), or death (`ERR-045`), pre-loading fresh shouts from **1,000 unique Host Invite `/s` lines** and softly pulsing the hardware-safe button at `30s`, `90s`, and `150s`.
- **User-Selectable Chat Channels (`Party` / `General Zone` / `Say`)**: Choose independently where **Points & Stack Jokes** (default: **Party `/p`** auto-send) and **Ask / Host / Thanks / Farewell Shouts** (default: **Say `/s`**) go via the Settings tab or `/snuggies channel`. Dynamically detects your zone's General channel (`/<id>`) via `GetChannelList()` with graceful `/s` fallback and strict 1-click hardware-safe `SecureActionButtonTemplate` compliance outdoors.
- **Automated `/party` Joke Cadence (Full `0–180s` & Refresh `0–60s`)**: Automatically posts 1 unique joke in `/p` (zero popups!) on Stack `1/3`, `2/3`, and `3/3`, plus `15s` and `45s` jokes during `3/3` Refresh Camps (`< 115m`), cancelling pending timers immediately if you leave early — or pops 1-click hardware-safe General/Say toasts when those channels are selected.
- **Mode A — Zero-Popup Auto Guest Checkout (`autoLeaveWhenRested`)**: On `3/3` or `60s` refresh completion, Guests automatically post a `/p` farewell joke, wait `1.75s`, leave the camp party via `C_PartyInfo.LeaveParty()`, and get a crisp Raid Warning cue (`"Tap Space/W to stand & roll!"`). **Hard `FU-084` Host Guard**: Hosts post a `HOST_LEAVE_LINES` wrap-up joke + Raid Warning and **NEVER** auto-leave while hosting!
- **4,500 Unique WoW: Forever Jokes + PvP Mismatch Advisory (`FU-084`)**: Non-repeating Fisher-Yates shuffle bags across 8 pools, advisory-only camp party PvP flag mismatch detection (`/snuggies pvp`), and 1-click non-leader Suggest Invite to Group Leader.
- **Unified 3-Tier `_G.IllusoryBiasHub` Minimap Consolidation (`IllusoryBiasHub.lua`)**: Displays Snuggies's own branded round `Media/Snuggies-Icon.tga` minimap button when installed solo (Left-Click: Snuggies Hub, Right-Click: Sleeping Bag Tracker, Shift-Click: Toggle Host, Drag: Move), automatically combines into the shared IllusoryBias Suite Quick Menu when 2+ standalones run without `WOWEngine`, and yields cleanly under `WOWEngine`'s round emblem when `WOWEngine` is installed — with a `"Keep Separate Minimap Icon"` opt-out checkbox in Settings and `/snuggies minimap`.
- **Peer-Synced Horde & Alliance Leaderboard + Dual Themes + Universal `_G.WOWEngineModules` Bridge**: Switch live between **IllusoryBias Navy & Gold** (`#0A192F` / `#F5A623`) and **Standard WoW In-Game** theme — registers both `Snuggies` and `SleepingBagTracker` in `_G.WOWEngineModules` (alongside backwards-compatible `_G.SnuggiesLoaded`) so standalone + **[WOWEngine](https://www.curseforge.com/wow/addons/wowengine)** share one zero-conflict instance seamlessly.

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
- `/snuggies guide` or `/snuggies tutorial` — Open the 4-Step Interactive Walkthrough Guide
- `/snuggies host` — Toggle Host Mode ON/OFF
- `/sleepbag` or `/snuggies quest` — Open the Lv14+ Cozy Sleeping Bag Quest Tracker & Cross-Continent Boat/Zeppelin Arrow (`pin`, `arrow`, `on`, `off`, `status`)
- `/snuggies channel [party|general|say]` — Show or set Snuggies chat channel (or granularly: `/snuggies channel points <mode>` & `/snuggies channel shouts <mode>`)
- `/snuggies toggle` | `on` | `off` — Toggle Host Auto-Invite Mode manually
- `/snuggies autoleave` — Toggle Mode A Guest Auto-Leave when Well-Rested (default ON; Hosts never auto-leave)
- `/snuggies automode` — Toggle Auto Host/Ask switching from Cozy Sleeping Bag (`211527`) cooldown
- `/snuggies raidwarn` — Toggle native Raid Warning alerts (`60m/45m/30m`, Host nudges & stand cues)
- `/snuggies lv60` (or `/snuggies maxlevel`) — Toggle `"Disable All Prompts at Level 60 (Max Level)"` (default ON)
- `/snuggies ask` or `/snuggies say` (`/snug s`) — Open 1-click Secure `/s` Ask (or Host Invite when hosting) toast outdoors, or say directly inside instances
- `/snuggies down` — Arm 5-minute Sleeping Bag Host Mode
- `/snuggies joke [1|2|3|ask|thanks|leave|hostleave|hostinvite]` — Inspect counts or preview any of the 4,500 joke lines
- `/snuggies suggest <PlayerName>` — Ask your party leader in `/p` to invite a nearby camper
- `/snuggies buffs` | `pvp` — Inspect detected Campfire/Tent/Sleeping Bag buffs or check camp PvP flag parity
- `/snuggies status` — Print current version, Host/AutoMode/AutoLeave/RaidWarn flags, buff status, and top faction leaders
- `/snuggies theme` — Toggle IllusoryBias Navy & Gold vs. Standard WoW theme
- `/snuggies minimap` — Toggle `"Keep Separate Minimap Icon"` opt-out for 3-tier IllusoryBias Suite minimap consolidation
- `/snuggies demo` — Preview the refresh toast (`demo host` / `demo ask`)
- `/snuggies testphrase <message>` — Test how the natural-language cuddle/bag/buff classifier evaluates any chat line

## CurseForge Project

- **CurseForge Project ID**: `1854001` (`https://www.curseforge.com/wow/addons/snuggies`)
- **Automated Publishing**: Tagged releases (`v*`) build and publish automatically via `.github/workflows/release.yml` (`BigWigsMods/packager@v2`).

*Built exclusively for World of Warcraft: Forever (`1.60.1` / `Interface 16001`). 100% free, zero paywalls, zero runtime HTTP, zero automation of protected Blizzard actions.*
