# Snuggies — CurseForge Rollout & Listing Kit (WoW: Forever 1.60.1)

Complete copy-paste metadata, badges, images, and release instructions to publish **Snuggies** to CurseForge (`World of Warcraft: Forever — 1.60.1 / Interface 16001`).

---

## 1. CurseForge Project Form Fields (Copy-Paste)

| Field | Value |
| :--- | :--- |
| **Game** | World of Warcraft (`WoW: Forever 1.60.1 / Interface 16001`) |
| **Project Name** | `Snuggies` |
| **URL Slug** | `snuggies` |
| **Author / Brand** | `IllusoryBias` |
| **Short Summary** *(230 chars — fits CurseForge 250-char limit)* | `Campfire & Cozy Sleeping Bag invite manager, humorous refresh toasts, TOS-compliant native macros, and peer-synced Horde & Alliance Snuggies Leaderboards with visual stats graphs — built exclusively for WoW: Forever (1.60.1).` |
| **Primary Category** | `Chat & Communication` |
| **Additional Categories** | `Buffs & Debuffs`, `Guild`, `Miscellaneous` |
| **Project Avatar / Icon** | `branding/snuggies_curseforge_icon.png` *(square 1:1 emblem, no text, crisp at 64px–400px)* |
| **Hero Banner Image** | `branding/snuggies_curseforge_banner.png` *(16:9 description header & gallery image #1)* |
| **Source Repository** | `https://github.com/IllusoryBias/Snuggies` |
| **Issue Tracker** | `https://github.com/IllusoryBias/Snuggies/issues` |
| **License** | `MIT License` *(100% Free — zero paywalls, ads, or donations)* |

---

## 2. Badges Strip (Markdown — Copy-Paste for CurseForge & README)

Replace `<PROJECT_ID>` with your numeric CurseForge Project ID once created:

```markdown
![WoW Forever 1.60.1](https://img.shields.io/badge/WoW%3A%20Forever-1.60.1%20%7C%20Interface%2016001-0A192F?style=for-the-badge&labelColor=F5A623)
![Blizzard TOS Compliant](https://img.shields.io/badge/Blizzard%20TOS-100%25%20Compliant-10B981?style=for-the-badge&labelColor=0A192F)
![Zero Custom Scripts](https://img.shields.io/badge/Macros-Zero%20%2Frun%20or%20%2Fscript-00AEFF?style=for-the-badge&labelColor=0A192F)
![Dual Visual Themes](https://img.shields.io/badge/Themes-IllusoryBias%20%26%20Standard%20WoW-F5A623?style=for-the-badge&labelColor=0A192F)
![WOWEngine Ready](https://img.shields.io/badge/WOWEngine-Zero--Conflict%20Sync-102A4A?style=for-the-badge&labelColor=F5A623)
```

Optional live download badge (add once Project ID is assigned):

```markdown
![CurseForge Downloads](https://img.shields.io/curseforge/dt/1854001?style=for-the-badge&logo=curseforge&color=F5A623&labelColor=0A192F)
```

---

## 3. Full CurseForge Project Description (Copy-Paste Markdown)

```markdown
![WoW Forever 1.60.1](https://img.shields.io/badge/WoW%3A%20Forever-1.60.1%20%7C%20Interface%2016001-0A192F?style=for-the-badge&labelColor=F5A623)
![Blizzard TOS Compliant](https://img.shields.io/badge/Blizzard%20TOS-100%25%20Compliant-10B981?style=for-the-badge&labelColor=0A192F)
![Zero Custom Scripts](https://img.shields.io/badge/Macros-Zero%20%2Frun%20or%20%2Fscript-00AEFF?style=for-the-badge&labelColor=0A192F)
![Dual Visual Themes](https://img.shields.io/badge/Themes-IllusoryBias%20%26%20Standard%20WoW-F5A623?style=for-the-badge&labelColor=0A192F)

# Snuggies — Campfire & Cozy Sleeping Bag Invite Hub

**Snuggies** is a lightweight, **100% free**, Blizzard TOS-compliant addon built exclusively for **World of Warcraft: Forever (`1.60.1` / `Interface 16001`)** by **IllusoryBias**.

Stop missing 3/3 Cozy Sleeping Bag XP stacks or juggling manual campfire invites — Snuggies handles seeker reminders, smart host auto-invites, playful campfire nudges, and peer-synced **Horde vs. Alliance Leaderboards** with a pure-Lua stats graph.

---

## Key Features

- **Campfire & Sleeping Bag Detection**: Automatically detects nearby **Cozy Fire** auras, your **Cozy Sleeping Bag** XP buff stacks (`0–3`) and remaining timer, bag casts, and bag ownership.
- **Humorous Refresh Toasts (Out of Combat)**: Pops a movable, dual-themed campfire reminder whenever your buff is missing, under 3 stacks, or under 10 minutes remaining — complete with a **1-click `"Ask for Snuggies (/s)"`** button and **15-minute snooze**.
- **Smart Host Auto-Invite**: When Host Mode is ON (via `/snuggies toggle`, `/snuggies down`, or automatically armed for 5 minutes when you drop your Cozy Sleeping Bag):
  - Automatically invites nearby players asking for `"snuggies"` / `"snug"` when your party has open slots (`< 5`), you are solo or group leader, out of combat, not AFK/DND, and not listed in LFG/Group Finder.
  - Instantly whispers `"Join me for some snuggies!!!"` and optionally pops a 1-click `/s` shout button.
  - Uses **multi-host random jitter (`0.25–1.10s`)** and addon-comm claim deduplication so multiple hosts never spam the same player.
- **Playful Derivative Redirect**: When someone asks for `"sleeping bag"`, `"bag inv"`, `"cozy bag"`, or `"camp inv"` without saying `"snuggies"`, gently whispers `"Ask for snuggies if you want an invite! ;)"` with a strict **5-minute per-player cooldown**.
- **3/3 Stack Turnover Toast**: Friendly reminder when guests reach 3/3 Sleeping Bag stacks so busy camps rotate smoothly.
- **Peer-Synced Horde & Alliance Leaderboards + Pure-Lua Stats Graph**:
  - Tracks **Horde Leaders**, **Alliance Leaders**, **Combined** rankings, faction crowns, **Horde vs. Alliance tug-of-war share**, and a **12-bucket Peak Camp Hours bar chart**.
  - Syncs automatically via `C_ChatInfo.SendAddonMessage` (`PARTY`, `RAID`, `GUILD`, `WHISPER`, and optional `SnuggiesNet` channel).
- **Dual Visual Themes**: Toggle live (no `/reload`) between **IllusoryBias Navy & Gold** (`#0A192F` / `#F5A623`) and **Standard WoW In-Game** styling.
- **Zero-Conflict WOWEngine Integration**: Already own **WOWEngine**? Running Snuggies standalone, embedded inside WOWEngine, or both together automatically shares one single instance, SavedVariables, and live theme switching.

---

## 100% Blizzard TOS-Compliant Native Macros (Zero `/run` or `/script`)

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

---

## Slash Commands

| Command | Action |
| :--- | :--- |
| `/snuggies` or `/snug` | Open the Snuggies Leaderboard & Stats Graph Hub |
| `/snuggies toggle` \| `on` \| `off` | Toggle Host Auto-Invite Mode |
| `/snuggies ask` | Say `"Looking for a snuggies invite!"` in `/s` |
| `/snuggies down` | Arm 5-minute Cozy Sleeping Bag Host Mode |
| `/snuggies status` | Print current Host Mode, Campfire/Buff status, and faction leaders |
| `/snuggies theme` | Toggle IllusoryBias Navy & Gold vs. Standard WoW theme |
| `/snuggies demo` | Preview the humorous campfire refresh toast |

---

## Blizzard TOS & Privacy Guarantee

- **100% Free Forever**: No paywalls, no premium tiers, no ads, no donation popups.
- **Strict WoW: Forever (`1.60.1`) Only**: Built exclusively for `Interface 16001`.
- **Hardware-Event Compliant**: Open-world `/say` messages are triggered **only** by explicit player clicks or native slash macros. Zero `/run`, zero `/script`, zero runtime HTTP calls, zero protected-function hooks.
```

---

## 4. CurseForge Gallery Screenshot Checklist (Synced with Mr. Mackey)

1. **Gallery Image #1 (Ready Now)**: `snuggies_curseforge_banner.png` — *Snuggies Hero Banner*
2. **`SHOT-025` (In-Game Capture)**: Humorous campfire refresh toast (`1920x1080`) showing `"Ask for Snuggies (/s)"` and `"Snooze 15m"` in both IllusoryBias Navy & Gold and Standard WoW themes.
   - **Title**: *"Never Miss a 3/3 Cozy Sleeping Bag Buff Again"*
3. **`SHOT-026` (In-Game Capture)**: Snuggies Main Hub (`1920x1080`) showing Horde & Alliance Leaderboards, Faction Tug-of-War bar, and 12-bucket Peak Camp Hours graph.
   - **Title**: *"Peer-Synced Horde vs. Alliance Snuggies Leaderboards & Peak Camp Stats"*

---

## 5. Final 5-Step Publish Sequence (Standalone `v1.0.0-beta.1`)

1. Create project **`Snuggies`** on https://authors.curseforge.com using Section 1 & upload `snuggies_curseforge_icon.png` as the project avatar and `snuggies_curseforge_banner.png` in Images/Description.
2. Copy the numeric **CurseForge Project ID** and add `## X-Curse-Project-ID: <PROJECT_ID>` to `Snuggies.toc`.
3. Create GitHub repository `https://github.com/IllusoryBias/Snuggies` and add your CurseForge API token as **`CF_API_KEY`** under *Settings → Secrets and variables → Actions*.
4. Initialize & push `C:\Users\gerdt\Github\Snuggies` to `origin/main`.
5. Push fresh annotated beta tag `v1.0.0-beta.1` (PowerShell single-quoted here-string) so `.github/workflows/release.yml` (`BigWigsMods/packager@v2`) packages and uploads directly to CurseForge!
