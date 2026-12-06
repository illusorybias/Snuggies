# Snuggies `v1.0.0` — Multi-Channel Viral Launch Copy Kit

- **Addon:** **Snuggies** (`v1.0.0`) by **IllusoryBias**
- **Target Game:** **World of Warcraft: Forever (`1.60.1` / `Interface 16001`)** *(strictly locked to WoW: Forever `Interface 16001`)*
- **CurseForge Listing:** `https://www.curseforge.com/wow/addons/snuggies` (Project ID `1854001`)
- **Companion Addon:** **WOWEngine** — `https://www.curseforge.com/wow/addons/wowengine`
- **Compliance Lock:** 100% Free Forever (MIT), zero paywalls/ads/donation popups, zero `/run` or `/script` macros, zero runtime HTTP, open-world `/say` strictly hardware-gated via `SecureActionButtonTemplate` or native `/snuggies` slash commands.
- **Status:** Ready to paste & publish once `v1.0.0` is live on CurseForge.

---

## 1. CurseForge Page Overview & Feature Blurb (`v1.0.0`)

> **Paste directly into the CurseForge Project Description** for `https://www.curseforge.com/wow/addons/snuggies`.

```markdown
![WoW Forever 1.60.1](https://img.shields.io/badge/WoW%3A%20Forever-1.60.1%20%7C%20Interface%2016001-0A192F?style=for-the-badge&labelColor=F5A623)
![Blizzard TOS Compliant](https://img.shields.io/badge/Blizzard%20TOS-100%25%20Compliant-10B981?style=for-the-badge&labelColor=0A192F)
![Zero Custom Scripts](https://img.shields.io/badge/Macros-Zero%20%2Frun%20or%20%2Fscript-00AEFF?style=for-the-badge&labelColor=0A192F)
![Dual Visual Themes](https://img.shields.io/badge/Themes-IllusoryBias%20%26%20Standard%20WoW-F5A623?style=for-the-badge&labelColor=0A192F)
![CurseForge Downloads](https://img.shields.io/curseforge/dt/1854001?style=for-the-badge&logo=curseforge&color=F5A623&labelColor=0A192F)

# Snuggies — Cozy Sleeping Bag & Campfire Invite Hub

**Snuggies** is a lightweight, **100% free**, Blizzard TOS-compliant addon built exclusively for **World of Warcraft: Forever (`1.60.1` / `Interface 16001`)** by **IllusoryBias**.

Stop realizing halfway through a grind that your **Cozy Sleeping Bag** `Well-Rested` stacks fell off—and stop playing frantic invite whack-a-mole in `/say` every time you unroll your bag at a busy **Cozy Fire**. Snuggies handles humorous 1-click seeker toasts, smart natural-language host auto-invites, smooth 3/3 camp rotation, and peer-synced **Horde vs. Alliance Snuggies Leaderboards** with a pure-Lua stats graph.

---

## What's Inside `v1.0.0`

- **Smart Campfire & `Well-Rested` Refresh Toasts (Persistent Until Covered):**
  - Automatically tracks **Cozy Fire** proximity, your **Cozy Sleeping Bag** `Well-Rested` stacks (`0–3`), Bonus XP coverage, and remaining duration.
  - Stays completely quiet when you already have **3/3 stacks + Bonus XP** (or `>= 60m` remaining).
  - Pops a movable, humorous toast with a hardware-safe **1-click `Ask for Snuggies (/s)`** button (`SecureActionButtonTemplate`). The toast stays open after clicking—with subtle `(Sent #N)` feedback if you want to ask again—and **auto-dismisses** the instant you join a party, hop into a bag, or reach full coverage.
- **Smart Host Auto-Invite + Natural-Language Cuddle/Bag Matcher:**
  - Unroll your **Cozy Sleeping Bag** (`/use Cozy Sleeping Bag` + `/snuggies down`, or let automatic bag-cast detection arm Host Mode for 5 minutes) and Snuggies automatically invites nearby players asking in `/s`, `/y`, or `/w` for **snuggies, cuddles, sleeping bag, tent, campfire, or rested XP buff**—whenever you have open party slots (`< 5`), are out of combat, and are not listed in LFG.
  - **Built-in Spam & False-Positive Guards:** Automatically ignores `WTB`/`WTS`/`LFM` dungeon spam, other host announcements, and post-buff `"thanks / 3/3 / leaving"` exits.
  - **Optional Playful Strict Mode:** Prefer to make campers say the magic word? Toggle strict `"snuggies"`-only mode in Settings to playfully whisper `"Ask for snuggies if you want an invite! ;)"` (with a 5-minute per-player cooldown).
  - **Multi-Host Deduplication:** Randomized jitter + addon-comm claim sync stops multiple Snuggies hosts at the same fire from double-whispering the same player.
- **Group + In-Bag Mode (`(N/5)` Live Controls):**
  - Already in a party and inside a Cozy Sleeping Bag? Party leaders get a 1-click **Host Invite** toast with a live `(N/5)` party counter that auto-hides at `5/5` full.
  - Non-leaders get a 1-click **Suggest Invite to Leader** button so nobody gets missed in a crowded camp.
- **3/3 Stack Turnover Helper:**
  - Friendly reminder toast when guests hit **3/3 `Well-Rested` stacks** so high-traffic campfires rotate smoothly.
- **Peer-Synced Horde vs. Alliance Leaderboard & Pure-Lua Stats Graph:**
  - Compete for top camp host across **Horde Leaders**, **Alliance Leaders**, and **Combined** tabs, complete with a live **Horde vs. Alliance tug-of-war share bar** and a **12-bucket Peak Camp Hours bar chart**.
  - Syncs natively peer-to-peer over `C_ChatInfo.SendAddonMessage` (`PARTY`, `RAID`, `GUILD`, `WHISPER`, and optional `SnuggiesNet` channel) — **zero external servers, zero runtime HTTP**.
- **Dual Visual Themes (Live Toggle, No `/reload`):**
  - Switch instantly between **IllusoryBias Navy & Gold** (`#0A192F` / `#F5A623`) and **Standard WoW In-Game** styling.
- **Zero-Conflict `WOWEngine` Companion:**
  - Want full **WoW: Forever (`1.60.1`)** leveling guides, gear/BiS tooling, and Forever utilities alongside your campfire hub? **Snuggies** pairs seamlessly with [**WOWEngine**](https://www.curseforge.com/wow/addons/wowengine), automatically sharing a single instance and live theme sync with zero conflicts.

---

## Slash Commands & 100% TOS-Compliant Macros

| Command | Action |
| :--- | :--- |
| `/snuggies` or `/snug` | Open the Leaderboard, Faction Tug-of-War & Peak Camp Hours Hub |
| `/snuggies toggle` \| `on` \| `off` | Toggle Host Auto-Invite Mode |
| `/snuggies ask` | Open the hardware-safe 1-click `Ask for Snuggies (/s)` toast outdoors |
| `/snuggies down` | Arm 5-minute Cozy Sleeping Bag Host Mode |
| `/snuggies status` | Print current Host Mode, `InBag`, `BonusXP`, buff stacks, and faction leaders |
| `/snuggies theme` | Toggle IllusoryBias Navy & Gold vs. Standard WoW theme live |
| `/snuggies demo` | Preview the humorous campfire refresh toast |
| `/snuggies testphrase <msg>` | Test how the natural-language matcher classifies any `/s` or `/w` message |

**1-Click Bag Drop Macro (Zero `/run` or `/script`):**
```text
/use Cozy Sleeping Bag
/snuggies down
```

---

## Blizzard TOS & Free-Forever Promise

- **100% Free Forever:** No paywalls, no premium tiers, no in-addon ads, no donation popups.
- **Exclusively WoW: Forever (`1.60.1` / `Interface 16001`):** Purpose-built for Forever's Cozy Fire & Cozy Sleeping Bag loop.
- **Strictly Hardware-Compliant:** Open-world `/say` actions run exclusively through `SecureActionButtonTemplate` clicks or native `/snuggies` slash commands. Zero `/run`, zero `/script`, zero runtime HTTP, zero protected-action automation.
```

---

## 2. `r/wowforever` Reddit Showcase Post

> **Posting Notes:** Attach **2–3 screenshots** (`SHOT-025` Refresh Toast dual-theme preview + `SHOT-026` Horde vs. Alliance Leaderboard & Peak Camp Hours Graph) as a gallery post or inline images. Double-check `r/wowforever` flair (e.g., `Addon` / `Resource`) before submitting.

### Title Options (Pick 1)
1. **Recommended:** `I made Snuggies (100% free WoW: Forever 1.60.1 addon) so nobody misses 3/3 Cozy Sleeping Bag stacks—or loses their mind hosting campfire invites`
2. **Humor-Forward:** `Tired of begging in /s for Cozy Sleeping Bag invites (or playing invite whack-a-mole when you drop yours)? Meet Snuggies v1.0.0 for WoW: Forever`
3. **Leaderboard Angle:** `Snuggies v1.0.0 for WoW: Forever (1.60.1): 1-click Sleeping Bag refresh toasts, smart cuddle/bag auto-invites, and a peer-synced Horde vs. Alliance Leaderboard`

### Post Body (Copy-Paste Markdown)

```markdown
Every WoW: Forever player knows the exact two halves of the Cozy Sleeping Bag loop:

1. **The Seeker half:** You run past a Cozy Fire, mean to refresh your `Well-Rested` stacks, get distracted, and realize 40 minutes later your buff fell off.
2. **The Host half:** You drop your Cozy Sleeping Bag to be nice, and suddenly six people are typing `"bag?"`, `"snuggies pls"`, `"cuddles?"`, and `"tent inv"` in `/say` while you're frantically right-clicking names—and two other hosts whisper the same person at once.

So I built **Snuggies (`v1.0.0`)**—a lightweight, **100% free**, Blizzard TOS-compliant addon built specifically for **World of Warcraft: Forever (`1.60.1` / `Interface 16001`)**.

**Download on CurseForge:** https://www.curseforge.com/wow/addons/snuggies

---

### What It Actually Does

* **Persistent, Humorous Refresh Toasts (Quiet When You're Covered):**
  * Tracks your **Cozy Fire** proximity, **Cozy Sleeping Bag** `Well-Rested` stacks (`0–3`), Bonus XP coverage, and remaining duration.
  * If you already have `3/3` + Bonus XP (or `>= 60m` left), it stays completely out of your way.
  * When you actually need a refresh, it pops a movable toast with a **1-click `Ask for Snuggies (/s)`** button. It stays open after clicking (with a little `(Sent #N)` counter in case the camp missed your first ask) and auto-hides the second you get invited, step into a bag, or hit full coverage.
* **Smart Host Auto-Invite (Understands Actual Campfire English):**
  * Drop your Cozy Sleeping Bag (auto-arms for 5 minutes on cast, or macro `/use Cozy Sleeping Bag` + `/snuggies down`) and Snuggies auto-invites nearby players asking for **snuggies, cuddles, sleeping bag, tent, campfire, or rested XP buff** when you have party room (`< 5`), aren't in combat, and aren't listed in LFG.
  * **Smart false-positive guards:** Ignores `WTB`/`WTS`/`LFM` dungeon spam, other hosts announcing their bag, and people saying `"ty 3/3 leaving"`.
  * **Multi-host jitter dedupe:** If two Snuggies hosts are at the same fire, they won't double-whisper the same player.
  * **Optional chaotic-good Strict Mode:** Want to force campers to actually say `"snuggies"`? Flip one checkbox in Settings and anyone asking for `"bag inv"` gets a playful whisper: *"Ask for snuggies if you want an invite! ;)"*
  * You can even test any chat phrase live with `/snuggies testphrase <message>`.
* **Group + In-Bag Mode & 3/3 Turnover:**
  * Party leaders in a bag get a 1-click Host Invite toast with a live `(N/5)` counter; non-leaders get a 1-click **Suggest Invite to Leader** button.
  * Friendly 3/3 stack turnover reminders help busy fires rotate smoothly.
* **Peer-Synced Horde vs. Alliance Leaderboard + Pure-Lua Stats Graph:**
  * Type `/snuggies` (or `/snug`) to view **Horde Leaders**, **Alliance Leaders**, a live **faction tug-of-war bar**, and a **12-bucket Peak Camp Hours** chart—synced purely peer-to-peer via `C_ChatInfo.SendAddonMessage` (zero external web calls).
* **Dual Themes:** Switch live between **IllusoryBias Navy & Gold** and **Standard WoW In-Game** styling with `/snuggies theme`.

---

### Transparency: 100% Free & Blizzard TOS-Compliant

I know people are rightly cautious about chat/invite addons, so here is exactly how Snuggies stays strictly inside Blizzard's rules:

* **Zero `/run` or `/script` macros** — native `/snuggies` slash commands only.
* **Hardware-gated open-world `/say`** — all `/s` buttons use `SecureActionButtonTemplate` with combat-lockdown guards (zero automated open-world `/say` spam and zero `ADDON_ACTION_BLOCKED` popups).
* **Zero runtime HTTP** — leaderboard sync uses WoW's built-in addon-comm channels only.
* **Free forever** — no paywalls, no ads, no donation nags.

*(Side note: if you also use my companion Forever addon [**WOWEngine**](https://www.curseforge.com/wow/addons/wowengine) for leveling guides and Forever utilities, Snuggies detects it automatically so they share one instance and live theme sync with zero conflicts—or run Snuggies completely standalone.)*

---

### Quick Commands to Try First
* `/snuggies demo` — preview the refresh toast right away
* `/snuggies` — open the Horde vs. Alliance Leaderboard & Peak Camp Hours graph
* `/snuggies testphrase can i get a cuddle inv pls` — see the natural-language matcher in action

If you run into any funny campfire phrasing the matcher should catch (or ignore), drop it in the comments and I'll tune it! Happy camping!
```

---

## 3. Discord Launch Announcement

> **Use the Full Announcement** in `#addon-releases` / `#announcements` (IllusoryBias Discord & WoW: Forever community servers). Use the **Compact Variant** for general chat channels with strict length guidelines.

### Full Discord Announcement (Copy-Paste)

```markdown
🔥 **SNUGGIES `v1.0.0` IS LIVE FOR WOW: FOREVER (`1.60.1`)!** 🏕️

Stop forgetting to refresh your **Cozy Sleeping Bag** `Well-Rested` stacks—and stop manually right-click inviting half the zone every time you drop a bag at a **Cozy Fire**.

**Snuggies** by **IllusoryBias** is **100% free**, lightweight, and **Blizzard TOS-compliant** (`Interface 16001` only).

### ✨ What's New in `v1.0.0`
- 🛏️ **Persistent 1-Click Refresh Toasts:** Stays silent when you have `3/3` + Bonus XP (or `>= 60m` left). Pops a movable, humorous toast with a hardware-safe **`Ask for Snuggies (/s)`** button (`(Sent #N)` feedback + auto-hides the moment you get invited, hop in a bag, or hit full coverage).
- 🤖 **Smart Host Auto-Invite + Natural-Language Matcher:** Auto-arms for 5 minutes when you drop your Cozy Sleeping Bag and invites nearby players asking for *snuggies, cuddles, sleeping bag, tent, campfire, or rested XP*—while ignoring `WTB`/`WTS`/`LFM` dungeon spam and `"ty 3/3"` exits!
- 😉 **Optional Strict `"snuggies"` Tease Mode:** Toggle Settings to playfully whisper *"Ask for snuggies if you want an invite! ;)"* to non-snuggies asks (with multi-host dedupe so hosts never double-whisper).
- 👥 **Group + In-Bag Mode & 3/3 Rotation:** Leaders get a live `(N/5)` Host Invite toast; non-leaders get a 1-click **Suggest Invite to Leader** button, plus friendly 3/3 stack turnover helpers.
- 🏆 **Peer-Synced Horde vs. Alliance Leaderboard & Stats Graph:** Live faction tug-of-war bar + 12-bucket **Peak Camp Hours** chart synced purely over WoW addon-comm (zero HTTP).
- 🎨 **Dual Live Themes:** Swap instantly between **IllusoryBias Navy & Gold** and **Standard WoW** styling.

### ⌨️ Slash Command Cheat Sheet (Zero `/run` or `/script`)
- `/snuggies` *(or `/snug`)* — Open Leaderboard & Peak Camp Hours Hub
- `/snuggies toggle` — Toggle Host Auto-Invite Mode ON/OFF
- `/snuggies down` — Arm 5-minute Sleeping Bag Host Mode *(pair with `/use Cozy Sleeping Bag`)*
- `/snuggies ask` — Trigger the 1-click hardware-safe `/s` seeker toast
- `/snuggies status` — Check Host Mode, `InBag`, `BonusXP`, and stacks
- `/snuggies theme` — Toggle IllusoryBias Navy & Gold / Standard WoW live
- `/snuggies demo` — Preview the humorous campfire toast
- `/snuggies testphrase <msg>` — Test how any chat ask is classified

### 🛡️ TOS & Companion Notes
✅ 100% Free Forever • Zero paywalls, ads, or donation popups • Zero `/run`, `/script`, or runtime HTTP • Hardware-safe `SecureActionButtonTemplate` `/say`
⚙️ **Running WOWEngine too?** Snuggies syncs seamlessly with **[WOWEngine](https://www.curseforge.com/wow/addons/wowengine)** (shared instance + live theme toggle, zero conflicts).

👉 **Download Snuggies on CurseForge:** https://www.curseforge.com/wow/addons/snuggies
💬 *Drop your best campfire screenshots or funniest `/snuggies testphrase` edge cases below!*
```

### Compact Discord Drop (General / Addon Showcase Channels)

```markdown
🏕️ **Snuggies `v1.0.0` (WoW: Forever `1.60.1`) is live on CurseForge!**
100% free, Blizzard TOS-compliant Cozy Sleeping Bag & campfire invite manager by **IllusoryBias**:
• Persistent 1-click **`Ask for Snuggies (/s)`** refresh toasts (stays quiet when you're covered at `3/3` + Bonus XP)
• Smart Host Auto-Invite with natural-language cuddle/bag/tent matching, `WTB`/`LFM` spam guards, and optional playful `"Ask for snuggies if you want an invite! ;)"` tease mode
• Peer-synced **Horde vs. Alliance Leaderboard** + **12-bucket Peak Camp Hours** graph (zero HTTP, zero `/run` or `/script`)
• Pairs zero-conflict with **WOWEngine** (`https://www.curseforge.com/wow/addons/wowengine`)

Try `/snuggies demo` or `/snuggies` after installing 👉 https://www.curseforge.com/wow/addons/snuggies
```

---

## 4. 30-Second YouTube Shorts / TikTok / Reels Script

- **Format:** 9:16 vertical (`1080x1920`), fast campfire-to-UI cuts, crisp subtitle pop-ins styled in **IllusoryBias Navy (`#0A192F`)** boxes with **Blizzard Gold (`#F5A623`)** highlight words.
- **Total Runtime:** `30 seconds` (`~78 spoken words` — natural energetic pace, zero rushed talking).
- **Audio Bed:** Cozy crackling campfire SFX (`0:00–0:09`) transitioning into upbeat tavern bounce beat (`0:09–0:30`) with crisp UI click pops on toast & invite moments.

### Second-by-Second Script & Shot Directions

| Time | Visual / Shot Direction | On-Screen Overlay Text | Voiceover (VO) |
| :--- | :--- | :--- | :--- |
| **0:00–0:03** *(Hook)* | Tight zoom on character standing by a glowing **Cozy Fire** in **WoW: Forever (`1.60.1`)**; buff bar flashes red showing expiring `Well-Rested` stacks. | **`STOP LOSING 3/3 SLEEPING BAG STACKS`** *(Gold highlight on `3/3`)* | "Still missing your 3-of-3 Cozy Sleeping Bag buff in WoW: Forever?" |
| **0:03–0:09** *(Campfire Problem)* | Quick chaotic split-cut: `/say` chat flooding with `"bag?"`, `"cuddles pls"`, `"tent inv"` while cursor frantically chases unit frames to right-click invite. | **`BEGGING IN /S... OR INVITE WHACK-A-MOLE`** | "Either you forget to refresh at the fire—or you drop your bag and spend five minutes playing invite whack-a-mole." |
| **0:09–0:17** *(1-Click Toast + Cuddle Chaos)* | **`SHOT-025` Live Motion:** Humorous **Snuggies** toast slides in cleanly (flash **IllusoryBias Navy & Gold** -> **Standard WoW** theme toggle). Cursor clicks **`Ask for Snuggies (/s)`** (`(Sent #1)` badge pops). Quick cut to Host unrolling Cozy Sleeping Bag: `/say` shows `"can i get cuddles?"` -> instant auto-invite + party ticks `2/5`, `3/5`, `4/5`! Pop optional tease bubble: `"Ask for snuggies if you want an invite! ;)"`. | **`1-CLICK /S TOAST • SMART AUTO-INVITE`** *(Subtitle pill: `Ignores WTB/LFM Spam`)* | "Meet **Snuggies**—100% free and Blizzard TOS-compliant. One click asks in `/say` and stays up until you're covered. Drop your bag, and it auto-invites anyone asking for snuggies, cuddles, or a tent—while ignoring dungeon spam." |
| **0:17–0:24** *(Leaderboard Reveal)* | **`SHOT-026` Live Reveal:** Type `/snuggies` -> Main Hub snaps open showing **Horde Leaders vs. Alliance Leaders**, the live **Faction Tug-of-War bar**, and the **12-bucket Peak Camp Hours** graph animating/zooming cleanly. | **`HORDE VS. ALLIANCE SNUGGIES LEADERBOARD`** *(Badge: `Peer-Synced • Zero HTTP`)* | "Plus, every camp host climbs the peer-synced **Horde versus Alliance Leaderboard** with live Peak Camp Hours." |
| **0:24–0:30** *(CTA + WOWEngine End-Card)* | Clean end-card over crackling Cozy Fire: **Snuggies** CurseForge icon + URL (`curseforge.com/wow/addons/snuggies`) centered; bottom-right subtle companion badge: **"Pairs zero-conflict with WOWEngine"** (`curseforge.com/wow/addons/wowengine`). | **`SNUGGIES v1.0.0 — FREE ON CURSEFORGE`** *(Sub-bar: `WoW: Forever 1.60.1 • Pairs with WOWEngine`)* | "Grab **Snuggies** free on CurseForge—and pair it with **WOWEngine** for the full WoW: Forever toolkit. Don't forget your sleeping bag!" |

### Ready-to-Paste Short Caption & Hashtags

```text
Stop losing your 3/3 Cozy Sleeping Bag stacks—or playing campfire invite whack-a-mole in WoW: Forever (1.60.1)! 🏕️🔥

Snuggies v1.0.0 is 100% free & Blizzard TOS-compliant on CurseForge:
✅ Persistent 1-click Ask for Snuggies (/s) refresh toasts
✅ Smart natural-language cuddle/bag/tent Host Auto-Invite
✅ Peer-synced Horde vs. Alliance Leaderboard + Peak Camp Hours graph
✅ Zero-conflict companion with WOWEngine

Download: https://www.curseforge.com/wow/addons/snuggies

#WoWForever #WorldOfWarcraftForever #WoWAddons #Snuggies #WOWEngine #CurseForge #MMORPG
```

---

## 5. Paired Visual Capture & Alt-Text Brief (Synced with Mr. Mackey)

| Shot ID | Target Frame (`1920x1080`, clean UI) | Suggested Overlay / Gallery Title | Alt Text (Accessibility & Reddit/CurseForge) |
| :--- | :--- | :--- | :--- |
| **`SHOT-025`** | Humorous campfire refresh toast near a **Cozy Fire** showing **`Ask for Snuggies (/s)`**, `(Sent #1)` feedback, and `Snooze 15m` — side-by-side or dual-frame comparing **IllusoryBias Navy & Gold** (`#0A192F` / `#F5A623`) vs. **Standard WoW** theme. | *"Never Miss a 3/3 Cozy Sleeping Bag Buff Again"* | `In-game WoW: Forever 1.60.1 screenshot of the Snuggies campfire refresh toast displaying a 1-click Ask for Snuggies (/s) button and Snooze 15m option in both IllusoryBias Navy & Gold and Standard WoW themes.` |
| **`SHOT-026`** | Snuggies Main Hub (`/snuggies`) displaying **Horde Leaders**, **Alliance Leaders**, the live **Horde vs. Alliance Tug-of-War share bar**, and the **12-bucket Peak Camp Hours** pure-Lua bar graph. | *"Peer-Synced Horde vs. Alliance Snuggies Leaderboards & Peak Camp Stats"* | `In-game WoW: Forever 1.60.1 screenshot of the Snuggies Main Hub window showing peer-synced Horde and Alliance camp host leaderboards, a faction tug-of-war share bar, and a 12-bucket Peak Camp Hours bar graph.` |
