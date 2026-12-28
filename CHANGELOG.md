# Changelog

## 1.1.2 (2026-12-28 — Automatic Prompt Suppression at Level 60 Max Level)

- **Automatic Level 60 Prompt Suppression (`S:IsMaxLevelSuppressed()` & `S:UpdateMaxLevelState()` in `Snuggies.lua`):**
  1. **Zero Automatic Prompts at Level 60 (Default ON, Seamless `v1.1.1` Upgrade):** Once your character reaches **Level 60** (`MAX_PLAYER_LEVEL = 60` in WoW: Forever `1.60.1` / `Interface 16001`), Snuggies automatically suppresses **100%** of automatic prompts, campfire/tent proximity toasts, Cozy Sleeping Bag reminders, expiring-buff Raid Warnings & sound cues (`PlaySound`), stack `1/3..3/3` & refresh banter chat reminders, party join/leave thank-you & clear-diamond popups, PvP mismatch nags, bag-cast auto-hosting, `/s` / `/y` / whisper auto-invites, and passive `SleepingBagTracker` popups. `db.settings.suppressAtMaxLevel` defaults to `true` when `nil`, so existing Level 60 characters upgrading from `v1.1.1` are immediately silent with zero `/snuggies reset` needed.
  2. **Live `PLAYER_LEVEL_UP` (`59 -> 60`) Frame-Timing & Combat-Safe Dismissal:** Tracks `S.playerMaxSeenLevel = math.max(newLevel, UnitLevel("player"))` on `PLAYER_LEVEL_UP` so even when Classic's `UnitLevel("player")` still returns `59` on the exact ding frame while `newLevel == 60` (both out of combat and mid-combat on a mob kill), Snuggies immediately cancels active camp/nudge/expiry timers and hides/disarms any open toast, pill, banner, or secure overlay with zero `ADDON_ACTION_BLOCKED` taint.
  3. **Manual `/snuggies` Hub Preserved + Opt-Out Checkbox in Settings (`FU-126` & `ERR-107` Intact for Lv 1-59):** Typing `/snuggies` (or clicking the minimap/compartment button) at Level 60 still opens Leaderboards, Stats Graphs, and Settings cleanly (`OFF (Level 60 Max)` status, zero auto-guide/buff nags), with a **`"Disable All Prompts at Level 60 (Max Level)"`** checkbox (checked `ON` by default, or `/snuggies lv60`) in case a Level 60 host ever wants to opt back in for low-level friends. Characters Levels `1-59` retain `100%` of `FU-126` (8-Capital-City auto-shutoff) and `ERR-107` (world inns behavior).

## 1.1.1 (2026-12-26 — Automatic Capital City Shutoff Across All 8 Horde & Alliance Capitals — FU-126)

- **Automatic Capital City Shutoff (`S:IsInCapitalCity()` & `S:UpdateCapitalCityState()`, `FU-126` in `Snuggies.lua`):**
  1. **Authoritative 8-Capital Detector (Horde & Alliance Parity):** Detects all 8 WoW: Forever (`1.60.1` / `Interface 16001`) Capital Cities — **Orgrimmar** (`1454`, `85`, `86` Cleft of Shadow), **Thunder Bluff** (`1456`, `88`), **Undercity** (`1458`, `90`), **Silvermoon City** (`1954`, `110`), **Stormwind City** / **Stormwind** (`1453`, `84`), **Ironforge** (`1455`, `87`), **Darnassus** (`1457`, `89`), and **The Exodar** / **Exodar** (`1947`, `103`) — via BOTH `C_Map.GetBestMapForUnit("player")` (walking `C_Map.GetMapInfo(id).parentMapID` up to 4 hops so sub-maps/micro-areas inside capitals are always caught) AND normalized exact `GetRealZoneText()` / `GetZoneText()` lookup.
  2. **Strict Forever `1.60.1` Dungeon & World-Inn Guardrails (`ERR-107` Preserved):** Zero `"city"` substring matching — WoW: Forever dungeons **"City of Dalaran"** (Lv 33–52) and **"The Drowned City"** (Lv 40), plus non-capital rested world inns (**The Crossroads**, **Goldshire**, **Booty Bay**, **Gadgetzan**, **Razor Hill**, **Brill**, etc. where `IsResting() == true` and `IsInCapitalCity() == false`), stay **100% ON**!
  3. **Full Automatic Capital-City Shutoff & Combat-Safe Cleanup:** Evaluates automatically on `PLAYER_LOGIN`, `PLAYER_ENTERING_WORLD`, `ZONE_CHANGED_NEW_AREA`, `ZONE_CHANGED`, `ZONE_CHANGED_INDOORS`, and `PLAYER_UPDATE_RESTING`. Whenever inside a Capital City, Snuggies turns **OFF** automatically (preserving your saved outdoor `hostEnabled` preference for when you leave town): suspends hosting & clears `_manualHostOverride`, clears self-host `{rt3}` Purple Diamond state (`ERR-065` safe, `0` direct `SetRaidTarget()` calls), cancels camp/nudge/expiry timers, hides & disarms `SnuggiesToastFrame` + all 4 `UIParent` secure action overlays (deferring protected overlay cleanup cleanly to `PLAYER_REGEN_ENABLED` if entered mid-combat with zero taint), suppresses all toasts, Raid Warnings, `/s` / `/y` / whisper / party auto-invites, bag-cast triggers, and addon-comm broadcasts, while still letting you view `/snuggies` Leaderboards/Stats/Settings in town with **`OFF (Capital City)`** status. Exiting a Capital City into the open world automatically lifts the shutoff and resumes Snuggies cleanly!

## 1.1.0.03 (2026-12-22 — Hotfix: Fix All `/s` Secure Button, City/Inn Toast & Chat Auto-Invite Bugs — ERR-107)

- **Fixed `ERR-107` (`/s` commands intermittently failing on Toast & Hub buttons, in Capital Cities/Inns, and on incoming `/s` requests):**
  1. **Eliminated `SetToplevel(true)` Window-Raise Swallowing `/s` Clicks (`Snuggies.lua`):** Clicking anywhere on `SnuggiesMainFrame` or `SnuggiesToastFrame` caused WoW's C++ `SetToplevel` manager to jump the window's `FrameLevel` above its `UIParent`-parented secure buttons (`SnuggiesToastSecureBtn`, `SnuggiesHubAskSecureBtn`, `SnuggiesHubHostToggleSecureBtn`, `SnuggiesHubBagDownSecureBtn`) for up to `200ms`, eating `/s` clicks on the dummy plain slot underneath. All 4 secure overlays now set `SetToplevel(true)`, stay strictly in `"HIGH"` strata (`ERR-045` Res-Popup safe — never `"DIALOG"`), anchor at `math.min(9000, math.max(winLevel, slotLevel) + 30)`, track `win:GetFrameLevel()` in `StoreOverlaySig` / `OverlaySigChanged`, and synchronously re-elevate on window `OnMouseDown`/`OnMouseUp`, `ToggleMainUI`, `RefreshMainUI`, and slot `OnEnter` (`0` swallowed clicks, `0` unintended shuffle-bag rotations on hover/tab switch).
  2. **Fixed `ActionButtonUseKeyDown` (`0` vs `1`) Edge Desync & Eagerly Pre-Armed All `macrotext` (`Snuggies.lua`):** Synced `useOnKeyDown` directly with the active `ActionButtonUseKeyDown` CVar (`ShouldFireOnEdge(btn, down)`), eagerly pre-populated valid `macrotext` / `macrotext1` across all 4 secure buttons before any click (plus live `RAID_TARGET_UPDATE` / `PLAYER_TARGET_CHANGED` refresh), kept `PreClick` strictly idempotent (never rotating joke lines before execution), and rotated to the next line strictly **once** in `PostClick` on the active firing edge across both `ActionButtonUseKeyDown = 0` and `1`.
  3. **Enforced Strict `<= 255`-Byte Macro Cap & Newline Sanitization (`Snuggies.lua`):** Added `SanitizeChatLine()` inside `GetChatMacroForChannel(..., reservePrefixBytes)`, `GetThankYouMessage()`, `WithHostDiamondMacro()`, and `WithClearDiamondMacro()` so chat text can never contain `\r`/`\n` or exceed `255` bytes — trimming cleanly at word boundary + `"..."` when paired with `/target player` + `/tm 3` (or `/tm 0`) + `/targetlasttarget` so **both** the Purple Diamond marker and `/say` message always execute (`9,003` generated macro combinations audited at `<= 255` bytes).
  4. **Fixed Capital City / Inn `IsResting()` Killing `/s` Ask Toasts + Mid-Combat Close Cleanup + `/snuggies say` (`/snug s`) (`Snuggies.lua`):** Stopped `PLAYER_UPDATE_RESTING`, `ShowRefreshToast()`, and `EvaluatePlayerBuffs()` from suppressing or destroying `/s` Ask & Refresh toasts when standing in Orgrimmar, Stormwind, Thunder Bluff, Ironforge, or Inns (`IsResting() == true`); isolated manual `/snuggies ask` & `/snuggies say` under `_toastKind = "ask"`; added unconditional `UnregisterStateDriver` + next-tick post-combat cleanup so windows closed mid-combat never leave an orphan `/s` button on `PLAYER_REGEN_ENABLED`; and added `/snuggies say` / `/snuggies s` (`/snug say` / `/snug s`) with automatic post-combat toast queueing.
  5. **Fixed Incoming `/s` (`CHAT_MSG_SAY`) Host Auto-Invite False-Negatives, `16001` Secret-String Shield & Manual `Toggle Host` Override (`Snuggies.lua`):** Upgraded `ClassifySnuggiesChat()` to scan all tokens before evaluating soft exclusions so polite `/s` requests (`"inv for snuggies pls ty"`, `"can i join snuggies thanks"`, `"are you full or room for snuggies?"`, `"snuggies inv before brd?"`) and all `500/500` `CHEEKY_ASK_LINES` return `INVITE` while keeping `"thanks for the snuggies!"`, `"hosting snuggies join me"`, `"camp is full"`, and `"lfm brd need tank"` as `IGNORE`; shielded `HandleChatMessage()` and `HandleAddonMessage()` with `IsSecretValueSafe()`; and added `_manualHostOverride` so manually toggling Host Mode ON (e.g. hosting a Tent/Campfire while Cozy Sleeping Bag `211527` is on CD) is never silently turned back OFF by `BAG_UPDATE_COOLDOWN`.

## 1.1.0.02 (2026-12-20 — Hotfix: Close, Drag & Open Every Snuggies Window in Combat — ERR-103)

- **Fixed `ERR-103` (Snuggies windows could not be closed, dragged or opened in combat):**
  - Root cause: four `SecureActionButtonTemplate` buttons (`SnuggiesToastSecureBtn`, `SnuggiesHubHostToggleSecureBtn`, `SnuggiesHubBagDownSecureBtn`, `SnuggiesHubAskSecureBtn`) were children of `SnuggiesToastFrame` / `SnuggiesMainFrame`, which implicitly protected both windows — so `X`, `Escape`, `/snuggies`, drag and re-open were blocked by combat lockdown (same class of bug fixed for ForeverPort as `ERR-100`).
  - Both windows now contain **zero** `Secure*` descendants. Every Toast / Hub button is a plain `UIPanelButtonTemplate` "slot"; the real hardware-secure click is received by a lazily-built, **UIParent-parented** secure overlay anchored exactly over its slot (scale-aware) only while the window is shown, not being dragged, and **out of combat**. A `[combat] hide; show` visibility state driver hides every overlay in combat with zero Lua taint, and `PLAYER_REGEN_ENABLED` cleans up if a window was closed mid-combat (no floating buttons, no stuck drivers).
  - `SnuggiesToastFrame` and `SnuggiesMainFrame` are now registered in `UISpecialFrames` (`Escape` closes them), the toast no longer needs `InCombatLockdown` guards around any `Hide()`, and both windows can be dragged and reopened mid-fight. In combat the Hub `Ask` slot shows `Ask (Combat)` (disabled) while `Toggle Host` / `Bag Down 5m` fall back to plain Lua (no Purple Diamond macro until combat ends).
  - **Zero behavior change out of combat:** every macro is byte-identical to `1.1.0.01` — Hub `Toggle Host` (`/target player` + `/tm 3` ON, `/tm 0` OFF), `Bag Down 5m`, `Ask` / `Host` label + line rotation, and the toast in all modes (host-bag click, ask/thank/host-invite/rested-tier rotation, clear Purple Diamond, wrap-up / farewell) incl. `(Sent #N)` feedback and the 412 / 468 px toast layouts.
  - Added a tiny 5 Hz overlay drift monitor (active only while an overlay is live and out of combat) so a toplevel raise, scale change or tracker docking can never leave a secure overlay misaligned or buried under its slot.
- **`SleepingBagTracker.lua` secret-value hardening:** `UnitLevel("player")` (7 call sites) now goes through `SafePlayerLevel()` (`pcall` + `issecretvalue` + `tonumber`, falling back to level 1), and map-position / facing / world-position numbers are filtered through `IsPlainNumber()` before any comparison or arithmetic (Interface 16001 / WoW 12.0 `attempt to compare a secret number value`).

## 1.1.0.01 (2026-12-20 — Hotfix: Complete Interface 16001 Secret-Number Hardening Across Cooldowns, Group Counts & Levels — ERR-101)

- **Fixed `ERR-101` (WoW 12.0 / Interface 16001 `attempt to compare a secret number value` Full Hardening — `Snuggies.lua`):**
  - Confirmed the original `Snuggies.lua:3797` `GetRaidTargetIndex` crash was already mitigated via `SafeGetRaidTargetIndex` (`ERR-088` in `v1.0.15.04`), and completed a full sweep across the remaining `16001` numeric API call sites in `Snuggies.lua`:
  - Extended `IsSecretValueSafe()` to check BOTH native `issecretvalue()` AND `NS.Compat.IsSecret` when hosted inside `WOWEngine`.
  - Wrapped `C_Container.GetItemCooldown` / `GetItemCooldown` (`start`, `duration`, `enable`), `C_Item.GetItemCount` / `GetItemCount`, `UnitLevel("player")`, and all `GetNumGroupMembers()` call sites with `pcall` + `SafeUnwrapNumber()` so no secret number returned by Blizzard's `12.0` engine can ever throw a comparison error.

## 1.1.0 (2026-12-15 — Simple 4-Step Interactive Walkthrough Tutorial — FU-107)

- **Simple 4-Step Interactive Walkthrough Tutorial (`SnuggiesGuideFrame`, `FU-107` in `Snuggies.lua`):**
  - Added a sleek, dual-theme (`Standard WoW` + `Modern Dark`), draggable **`SnuggiesGuideFrame`** (`500x365`, `HIGH` strata, `SetToplevel(true)`, auto-hides on death) covering:
    - **Step 1 — Welcome to Snuggies:** Cozy Sleeping Bag + Campfire/Tent Well-Rested XP buff stacks, refresh timers, Raid Warnings, and live buff readout.
    - **Step 2 — Hosting a Cozy Spot:** Host Mode, Purple Diamond (`{rt3}`) auto-marking & clean hardware-safe `/tm 0` clear, persistent 1/5–4/5 Host Invite toast, and live bag-ready readout.
    - **Step 3 — Joining, Auto-Invites & Tent Calls:** 1-click joining, TOS-safe thank-you `/say` lines with Tent XP% checks, automated `/p` stack jokes, and clean Guest auto-leave.
    - **Step 4 — Quick Commands & Tips:** `/snuggies`, `/snuggies host`, `/snuggies guide`, `/snuggies demo`, plus live **Switch Theme** toggle.
  - Added **`? Guide`** button in the Snuggies Hub header (zero overlap with `Get Sleeping Bag!` and `X` close controls), **`/snuggies guide`** / **`/snuggies tutorial`** / **`/snuggies host`** slash commands, `Snuggies Quick Guide` in `IllusoryBiasHub` quick menu, and exposed **`Snuggies:ShowGuide(step)`** API for `WOWEngine`'s Core Tutorial Hub.
  - Added smart first-open guard (`db.guideSeen` / `db.hideAutoGuide` + `"Don't show automatically"` checkbox): shows once on first explicit Hub open in standalone mode ONLY (zero login popup spam, zero multi-popup collision when hosted inside `WOWEngine`).
  - Verified **`overlaps=0, overflows=0`** via automated 2D bounding-box geometry check, `lua_validator.py` `EXIT 0`, `non_ascii=0`, and `0` `issecretvalue` / TOS issues.

## 1.0.15.04 (2026-12-15 — P0 Hotfix: Fix WoW 12.0 Secret Number Value Error on GetRaidTargetIndex — ERR-088)

- **Fixed `ERR-088` (`Snuggies.lua:3797: attempt to compare a secret number value` on WoW 12.0 / `Interface 16001`):**
  - Added `IsSecretValueSafe()` (`issecretvalue`), `SafeUnwrapNumber()`, `SafeUnwrapString()`, `SafeGetRaidTargetIndex("player")`, and `IsPlayerMarkedDiamond()` double-shielding `GetRaidTargetIndex("player")` and `ScanUnitBuffs()` aura fields inside `pcall` so Blizzard secret values can **MATHEMATICALLY NEVER** throw a comparison error.
  - When `GetRaidTargetIndex("player")` returns a secret value, `IsPlayerMarkedDiamond()` falls back gracefully to `S._hostDiamondApplied` (kept accurately synced across secure Host ON/OFF and Bag Down clicks) so `/target player` + `/tm 3` and `/tm 0` continue working seamlessly with `0` Lua errors and `0` direct `SetRaidTarget()` calls.

## 1.0.15.03 (2026-12-14 — Hotfix: Fix ERR-075 Purple Diamond Drop-Off When Done Hosting)

- **Fixed Host Purple Diamond (`{rt3}`) Not Dropping Off When Done Hosting (`ERR-075` in `Snuggies.lua`):**
  - Fixed `SyncHostDiamondMarker()`, `ToggleHostMode()`, `GROUP_ROSTER_UPDATE` (party disband), and 5-minute `ArmBagDown` expiry (`ScheduleBagExpiryCheck`) where `ClearHostDiamondMarker` previously passed `offerToast = false`, silently leaving `{rt3}` stuck on the player's head after hosting finished.
  - Added `WithClearDiamondMacro()` to Host Wrap-Up / Farewell secure buttons (`ShowLeavePartyToast` / `ShowFarewellToast`) so 1 click sends the host wrap-up joke AND clears `{rt3}` simultaneously via native `/target player` + `/tm 0` + `/targetlasttarget` (`/cleartarget`).
  - Added live `GetRaidTargetIndex("player") == 3` detection (no longer reliant on fragile local booleans) with a 0.35s deferred check on `ToggleHostMode(false)` (instant silent clear from secure Hub `Toggle Host` button; immediate 1-click **`Done Hosting -- Clear Purple Diamond`** secure toast if toggled OFF via `/snug host`, Quick Menu, bag exit, 5m timer expiry, or leaving party), combat deferral via `PLAYER_REGEN_ENABLED`, and automatic toast dismissal on `RAID_TARGET_UPDATE` the instant `{rt3}` clears!
  - Maintained **100% Blizzard TOS & `ERR-065` safety**: zero direct `SetRaidTarget()` Lua calls, zero `/run`, zero `/script`, zero `SetAttribute` in combat.

## 1.0.15.02 (2026-12-14 — Hotfix: Fix ERR-068 Host Purple Diamond /tm Syntax & Secure Host Buttons)

- **Fixed Host Purple Diamond (`{rt3}`) Not Applying (`ERR-068` in `Snuggies.lua`):**
  - Fixed invalid `/tm [@player] 3` / `/tm [@player] 0` macro syntax: WoW's native `/tm` parses `tonumber(msg)` directly and ignores macro conditionals like `[@player]`. Replaced with 100% native, zero-taint `/target player` + `/tm 3` + `/targetlasttarget` (or `/cleartarget` when no target, or plain `/tm 3` when already targeting self) — zero `/run`, zero `/script`, zero direct `SetRaidTarget()` Lua calls!
  - Enabled hardware-secure Purple Diamond marking BOTH solo (`1/5`) and in a 5-man party (leader/assistant), strictly checking `GetRaidTargetIndex("player") ~= 3` in `PreClick` (out of combat) so `/tm 3` never accidentally toggles an existing Purple Diamond OFF, and `/tm 0` only runs when marked `3`.
  - Converted Snuggies Hub **`Toggle Host`** (`SnuggiesHubHostToggleSecureBtn`) and **`Bag Down 5m`** (`SnuggiesHubBagDownSecureBtn`) to `SecureActionButtonTemplate` buttons with live out-of-combat `PreClick` macro updates, plus `PreClick` refresh on `SnuggiesToastSecureBtn` (`Host a Snuggie!`, `Invite for Snuggies`, `Clear Diamond`) and `SnuggiesHubAskSecureBtn`, backed by `RAID_TARGET_UPDATE` & `PLAYER_TARGET_CHANGED`.

## 1.0.15.01 (2026-12-14 — Hotfix: Fix ERR-065 ADDON_ACTION_BLOCKED on Host Bag Placement)

- **Fixed `ADDON_ACTION_BLOCKED` on Host Sleeping Bag Placement (`ERR-065` in `Snuggies.lua`):**
  - Removed all direct Lua `SetRaidTarget()` calls from non-hardware timers/events (`ArmBagDown`, `OnSleepingBagPlaced`, `UNIT_SPELLCAST_SUCCEEDED`, `UNIT_AURA`, `GROUP_ROSTER_UPDATE`, `PLAYER_DEAD`, `PLAYER_LOGOUT`) and solo (`1/5`) execution, which triggered Blizzard's C++ `ADDON_ACTION_BLOCKED` popup on WoW: Forever (`Interface 16001`).
  - Migrated Host Purple Diamond (`{rt3}`) marking to 100% hardware-secure native Blizzard `/tm [@player] 3` macrotext inside `SecureActionButtonTemplate` (`Host a Snuggie!`, `Invite for Snuggies`, and Snuggies Hub Host button) — strictly gated on being in a 5-man party as leader/assistant, out of combat, and not already marked `3`.
  - Added a 1-click hardware-secure `Clear Diamond (/tm 0)` toast (`SecureActionButtonTemplate`) when stepping out of your Cozy Sleeping Bag while still wearing `{rt3}` in a party — zero direct `SetRaidTarget()` calls anywhere in the addon!
  - Deferred parent toast `Hide()` out of synchronous `SecureActionButtonTemplate` `PostClick` callbacks (`_hostBagClick`, `_leaveAfterSay`, `_hideAfterSay`) so Blizzard's secure click frame stack unwinds cleanly before the frame hides.

## 1.0.15 (2026-12-14 — Zero-Lag Mob & Container Loot Optimization in SleepingBagTracker)

- **Eliminated Mob & Container Loot Lag (`SleepingBagTracker.lua`):**
  - Replaced `BAG_UPDATE_DELAYED`'s full 5-bag (`80–120` slot) `ContainerHasSleepingBag` + `GetItemInfo` scan with an instant **`O(1)` `GetItemCount(211527)` fast check**: looting regular mob/container items now allocates `0` tables, scans `0` bag slots, and schedules `0` timers!
  - Added combat deferral (`InCombatLockdown()` → single deferred flush on `PLAYER_REGEN_ENABLED`) and bumped `ScheduleSleepingBagCheck` trailing debounce to `0.5s`.
  - Short-circuited `BAG_UPDATE_DELAYED`, `QUEST_LOG_UPDATE`, and `QUEST_WATCH_UPDATE` immediately when a character already owns Cozy Sleeping Bag (`211527`), has disabled the tracker, or is under Level 14.
  - Restricted slot-by-slot bag/bank scans strictly to initial login/reload and explicit `BANKFRAME_OPENED` / `PLAYERBANKSLOTS_CHANGED` checks.
- **Verified `Snuggies.lua` & `IllusoryBiasHub.lua` Clean:** Confirmed `0` `BAG_UPDATE`/`LOOT` hooks (`BAG_UPDATE_COOLDOWN` remains combat-gated + `0.5s` throttled). Synced version `1.0.15` for byte-identical `WOWEngine v1.61.13` mirror parity.

## 1.0.14 (2026-12-13 — Host Purple Diamond ({rt3}) Auto-Marker)

- **Host Purple Diamond (`{rt3}`) Auto-Marker (`Snuggies.lua`):**
  - Automatically marks the Host with a **Purple Diamond** (`SetRaidTarget("player", 3)`) when hosting a Cozy Sleeping Bag camp (dropping bag / `ArmBagDown`, toggling Host Mode ON, entering/re-entering a Cozy Sleeping Bag while hosting, and re-verifying on `GROUP_ROSTER_UPDATE` when a party forms or leadership resolves).
  - Automatically clears the Purple Diamond (`SetRaidTarget("player", 0)`) the moment you **leave the Cozy Sleeping Bag**, turn Host Mode **OFF**, leave the Snuggies group while outside a bag, die, zone, or log out — and cleanly re-applies `3` if you step back into a sleeping bag while still hosting!
  - Strictly checks group leader/assistant permission and ONLY clears when `GetRaidTargetIndex("player") == 3` so raid-leader markers are never overwritten or wiped.
  - Added `"Mark Host with Purple Diamond ({rt3}) while hosting; auto-clear on leaving sleeping bag"` checkbox in Settings (`db.hostDiamondMarker`, default ON).

## 1.0.13 (2026-12-13 — Unified 3-Tier IllusoryBiasHub Minimap Consolidation & Matrix Card)

- **Bundled Shared `IllusoryBiasHub.lua` (`hub.rev = 1`, byte-identical across `WOWEngine`, `Snuggies`, and `ForeverWaves`):** Loaded first in `Snuggies.toc` to govern 3-tier suite minimap consolidation cleanly on `PLAYER_LOGIN`:
  - **Solo Standalone:** Displays Snuggies's own branded round `Media/Snuggies-Icon.tga` minimap button (Left-Click: Snuggies Hub, Right-Click: Sleeping Bag Tracker, Shift-Click: Toggle Host, Drag: Move with `0`-CPU idle drag handler).
  - **2+ Standalones (No `WOWEngine`):** Auto-combines into the shared **IllusoryBias Forever Suite** minimap Quick Menu listing `Snuggies Hub` and `Sleeping Bag (Lv14+)` (`SB:ToggleUI()`).
  - **With `WOWEngine` Installed:** Automatically yields/absorbs under `WOWEngine`'s round emblem while registering the dynamic `Snuggies Camp Leaderboards & Stats` Matrix Hub card.
- **Opt-Out Toggle & Slash Command:** Added `"Keep Separate Minimap Icon"` checkbox in Settings (`db.separateMinimapIcon`) and `/snuggies minimap` quick toggle synced directly with `_G.IllusoryBiasHub:RefreshMinimapButtons()`.
- **100% Byte-Identical Parity:** Aligned `S.VERSION = "1.0.13"` and `SB.VERSION = "1.0.13"` across `IllusoryBiasHub.lua`, `Snuggies.lua`, `SnuggiesJokes.lua`, and `SleepingBagTracker.lua` for exact SHA-256 mirror parity with `WOWEngine\Modules\WOWEngine_Snuggies\`.

## 1.0.12 (2026-12-13 — AddOn List Tree Grouping, Custom Icon & WOWEngine Modular Sub-Addon Parity)

- **WoW AddOn List Tree Grouping & Custom Icon (`Snuggies.toc`, `Media/Snuggies-Icon.tga`):** Added `## Group: WOWEngine`, `## Category: Professions`, and a crisp custom `64x64` uncompressed 32-bit RGBA TGA icon (`## IconTexture: Interface\AddOns\Snuggies\Media\Snuggies-Icon`) so standalone `Snuggies` nests cleanly under the `WOWEngine` AddOn List tree with native icon branding while keeping `## Interface: 16001`, `## OptionalDeps: WOWEngine`, and `## X-Curse-Project-ID: 1854001`.
- **100% Byte-Identical `WOWEngine_Snuggies` Sub-Addon Parity:** Aligned `S.VERSION = "1.0.12"` and `SB.VERSION = "1.0.12"` across `Snuggies.lua`, `SnuggiesJokes.lua`, and `SleepingBagTracker.lua` for exact SHA-256 parity with `WOWEngine v1.61.9`'s prefixed `Modules/WOWEngine_Snuggies/` child sub-addon (zero folder collisions, zero duplicate frames/events via `_G.WOWEngineModules`).

## 1.0.11 (2026-12-12 — Mutually-Exclusive Sleeping Bag Arrow & Main Window UX — FU-095)

- **Mutually-Exclusive Arrow ↔ Main Window State Machine (`SleepingBagTracker.lua`, `FU-095`):** Eliminated dual-window screen clutter so the compact Directional Arrow and Main Quest Tracker window are **never** both on screen at the same time:
  - **Arrow Shown → Main Window Auto-Hides:** Opening the Nav Arrow (via `Arrow`, `Pin / Track`, or `/sleepbag arrow`) automatically hides `WOWEngineSleepingBagFrame`, and passive quest/bag updates seamlessly advance the Arrow to the next step without popping the Main Window back up.
  - **Manual Arrow Close (`X` or `/sleepbag arrow` off) → Main Window Restores:** Clicking `X` on `WOWEngineSleepingBagArrowFrame` or toggling `/sleepbag arrow` off immediately restores `WOWEngineSleepingBagFrame` for step inspection or dismissal.
  - **Main Window Close (`X`) → Fully Closed:** Closing `WOWEngineSleepingBagFrame` when the Arrow isn't up closes everything cleanly. Explicitly opening the Main Window (`/sleepbag` or Hub button) cleanly hides any active Arrow.
  - **Strict Safety Guards Preserved (`ERR-045` / Item `211527`):** Death/ghost (`PLAYER_DEAD` / `UnitIsDeadOrGhost`), owning/looting Cozy Sleeping Bag (`211527`), and explicit character disable (`/sleepbag off`) hide both windows and **never** pop the Main Window back up.
- **All `v1.0.9` / `v1.0.10` Optimizations & Breadcrumbs Preserved:** Zero-alloc 20 Hz arrow hot path, `FU-094` secret-path breadcrumbs, `HIGH` strata, `SetToplevel(true)`, `0` `DIALOG` frames, `0` global leaks, `0` unlocalized stdlib calls.

## 1.0.10 (2026-12-12 — Auto-Advancing Secret-Path Breadcrumbs for Cozy Sleeping Bag Tracker — FU-094)

- **Auto-Advancing Secret-Path Breadcrumbs (`SleepingBagTracker.lua`, `FU-094`):** Added verified multi-leg approach waypoints (`waypoints`) with smart proximity/zone skip-guards across the Lv14+ Cozy Sleeping Bag (`211527`) questline (Horde & Alliance parity):
  - **Step 3 (`79980`, Stonetalon Mountains `1442`):** Routes first to hidden trail entrance `50.9, 52.3` (`30 yd` latch, or skips automatically if already on the upper trail `x < 48`, `y 48..56` or within `35 yds` of Pocket Litter `40.8, 52.6`), then flips seamlessly to `40.8, 52.6`.
  - **Step 5 (`79975`, Loch Modan `1432`):** Routes onto Stonewrought Dam top walkway `46.1, 13.6` (`35 yd` latch, or skips if within `25 yds` of `49.4, 12.9`), then guides to the north-ledge drop at `49.4, 12.9`.
  - **Step 6 (`79976`, Hillsbrad `1424` -> Arathi `1417`):** Enforces the mandatory Hillsbrad cart-jump approach `87.3, 49.6` (`25 yd` latch, even if standing in Arathi Highlands!) unless already atop Thoradin's Wall within `20 yds` of `22.5, 24.1`, then flips to Messenger Bag & Satchel at `22.5, 24.1`.
  - **Steps 1, 2 & 4:** Crisp verified subtitles for Barrens (`46.4, 73.9`), Westfall (`37.4, 50.7`), and Stonetalon hilltop jump (`39.6, 49.8`).
- **Cross-Continent Transit -> Breadcrumb -> Final Objective + Live Pin Auto-Advance:** Preserves `ERR-060` cross-continent Boat/Zeppelin routing first, then auto-advances BOTH the rotating directional arrow (`Path 1/2` -> `Path 2/2` with subtle chime) AND active TomTom / native Blizzard map pins the instant you pass each breadcrumb trigger radius (including a `0`-CPU-when-idle watcher for TomTom-only users).
- **Zero-Alloc `v1.0.9` Performance Preserved:** Reuses `routeScratch` / `transitScratch`, caches header/subtitle/distance formatting, and passes with `0` Lua errors, `0` TOS hits, `0` global leaks, `0` unlocalized stdlib calls, and `SetToplevel(true)` on every frame.

## 1.0.9 (2026-12-12 — Full Lua Performance, Zero-Alloc Arrow & C++ Event Filtering Sweep)

- **P1 C++ Engine-Level Event Filtering (`Snuggies.lua`):** Moved `UNIT_AURA` and `UNIT_SPELLCAST_SUCCEEDED` to `RegisterUnitEvent(..., "player")` and `UNIT_FACTION` to dedicated unit-filtered listeners (`"player"`, `"party1"`..`"party4"`), eliminating 99%+ of non-player aura/cast/faction Lua dispatches in 40-man raids and crowded cities.
- **P1 Zero-Allocation 20 Hz Directional Arrow Hot Path (`SleepingBagTracker.lua`):** Reused module-level scratch tables (`routeScratch` / `transitScratch`), cached resolved cross-continent Boat/Zeppelin transit legs per `(map, continent, faction, step)` plus zone world sizes, gated header/subtitle and distance `string.format` updates strictly on step/transit/integer-yard transitions, and localized all hot `math_*` / `str_*` / `tinsert` stdlib helpers (`0` CPU when hidden, near-zero GC while active).
- **P2 Combat GCD Cooldown Gate (`Snuggies.lua`):** Short-circuited `BAG_UPDATE_COOLDOWN` immediately while `InCombatLockdown()` and throttled out-of-combat checks to `0.5s`, removing per-GCD combat overhead completely.
- **P2 Cached General Zone Channel Resolution (`Snuggies.lua`):** Cached `GetGeneralChannelInfo()` (`genId, genName`) and invalidated strictly on `CHANNEL_UI_UPDATE`, `ZONE_CHANGED_NEW_AREA`, and `PLAYER_ENTERING_WORLD`, using zero-table `select()` scanning over `GetChannelList()` instead of allocating temporary tables/closures.
- **P3 Stdlib Localization & Repo Hygiene:** Localized all remaining `string.*`, `math.*`, and `table.*` calls across `Snuggies.lua` and `SleepingBagTracker.lua` (`0` unlocalized stdlib calls, `0` global leaks, `0` `DIALOG` frames, `SetToplevel(true)` preserved) and added `branding/shots/` to `.gitignore`.

## 1.0.8 (2026-12-12 — Bundled Lv14+ Sleeping Bag Quest Tracker w/ Cross-Continent Boat/Zeppelin Arrow & Universal Suite Bridge)

- **Bundled Cozy Sleeping Bag Quest Tracker (`SleepingBagTracker.lua`, `ERR-060` / `FU-091`):**
  - Bundled the full 6-step Horde & Alliance Lv14+ Cozy Sleeping Bag quest tracker directly inside `Snuggies` with 100% standalone zero-dependency execution (persisting per-character progress in `SnuggiesDB.sleepingBagTracker` when standalone, or `WOWEngineDB` when `WOWEngine` is installed).
  - Includes the live rotating **Cross-Continent Boat/Zeppelin Directional Arrow** (`0` CPU when hidden, `HIGH` strata, `SetToplevel(true)`), automatically routing to the fastest faction-legal dock or zeppelin tower (Orgrimmar/Undercity/Grom'gol Zeppelins, Ratchet/Booty Bay, Menethil/Auberdine/Theramore, and Teldrassil/Rut'theran) and auto-flipping TomTom / Map Pins straight to the quest objective upon continent arrival.
- **Seamless Snuggies Lifecycle Tie-In & Auto-Handoff:**
  - Added a **`Get Sleeping Bag! (Route)`** button in the Snuggies Hub header and **`Get Bag Route`** option on Ask refresh toasts whenever a Lv14+ character does not yet own Item `211527`.
  - Added `/sleepbag` (and `/sleepingbag` / `/snuggies quest [pin|arrow|on|off|status]`) slash commands and synced dual-theme switching (IllusoryBias Navy/Gold vs. Standard WoW) across both windows.
  - Once Cozy Sleeping Bag (`211527`) is looted/completed, the quest tracker automatically retires and hands off seamlessly to Snuggies Host Mode (`OnSleepingBagQuestOwned()`).
- **Universal `_G.WOWEngineModules` Zero-Conflict Bridge:** Upgraded `Snuggies.lua` to publish `_G.WOWEngineModules["Snuggies"]` alongside backwards-compatible `_G.SnuggiesLoaded` / `_G.Snuggies` and preserved `_G.WOWEngineModules["SleepingBagTracker"]` single-instance guards so running standalone `Snuggies` + `WOWEngine` loads strictly one instance (`0` duplicate frames, arrows, or events) with 100% SHA-256 portable parity across all 3 Lua files.

## 1.0.7 (2026-12-11 — User-Selectable Party / General Zone / Say Chat Channels)

- **User-Selectable Chat Channels (`Party` / `General Zone` / `Say`):** Players can now choose independently where **Points & Stack Jokes** (`pointsChatChannel`, default: `PARTY`) and **Ask / Host / Thanks / Farewell Shouts** (`shoutChatChannel`, default: `SAY`) are posted — saved in `SnuggiesDB.settings` (or `WOWEngineDB.snuggies.settings`).
- **Dynamic Zone General Channel Resolution (`GetChannelList()` / `GetChannelName()`):** Automatically detects your current zone's General channel ID (`/<id>`, supporting localized `_G.GENERAL`, 3-tuple and 2-tuple returns, and 100% Horde + Alliance parity) and refreshes automatically on `CHANNEL_UI_UPDATE` and `ZONE_CHANGED_NEW_AREA`, gracefully falling back to `/s` if not joined in General (or when solo in Party mode).
- **100% Blizzard TOS & WoW: Forever (`1.60.1`) Hardware-Event Compliant:**
  - **`Party (/p)` Points (Default):** Preserves Mode A zero-popup automatic Stack `1/3`, `2/3`, `3/3`, Refresh (`15s`/`45s`), and Wrap-Up/Farewell jokes directly in Party chat.
  - **`General Zone` & `Say (/s)` Outdoors:** Zero automated outdoor `SendChatMessage(..., "CHANNEL"|"SAY")` calls — all General and Say messages fire strictly through 1-click hardware-safe `SecureActionButtonTemplate` buttons (`/<id> <line>` or `/say <line>`), with secondary `Send in /p` actions when grouped and full `FU-084` Host protection preserved.
- **Settings UI & Slash Commands:** Added two 3-button channel selector rows (`Party (/p)` | `General (/<id>)` | `Say (/s)`) with active highlights, live resolved status readouts, hover tooltips, and a Blizzard TOS note in `Settings & Macros`, plus `/snuggies channel [party|general|say]`, `/snuggies channel points [party|general|say]`, `/snuggies channel shouts [say|general|party]`, and updated `/snuggies status`. 100% SHA-256 byte-identical companion mirror synced to `WOWEngine`.

## 1.0.6 (2026-12-10 — Mode A Zero-Popup Camp Automation & Raid Warning Alerts — FU-089)

- **Raid Warning Milestones (`60m -> 16m`) & Last-15m Clickable Popup (`FU-089`):** Replaced `<= 60m` popup spam with native client-side `RaidNotice_AddMessage(RaidWarningFrame, ...)` alerts (+ optional `SOUNDKIT.RAID_WARNING`) at `60m`, `45m`, and `30m` showing Host Ready vs. Ask Mode status. The clickable `[Host a Snuggie!] / [Ask Instead (/s)] / [Snooze 15m]` toast now appears only in the final `15` minutes (`<= 15m`), preserving `ERR-052` `[Snooze 15m]` + `X` snooze, `ERR-050` `SetToplevel(true)`, and `ERR-045` `HIGH` strata / death-hide safety.
- **Auto-Toggle Host vs. Ask Mode (`211527` Cooldown Sync):** Added `S:SyncAutoHostMode()` (`autoToggleHostByBag`, default ON, `/snuggies automode`) to automatically enable Host Mode (whisper auto-invite) when Cozy Sleeping Bag (`211527`) is owned and off cooldown, and switch to Ask Mode when on cooldown. **Host Lock Guard:** keeps Host Mode locked ON for the full active camp while `time() <= bagDownUntil` or `hostedCurrentGroup` is true.
- **Host Invite Nudge Cadence (`30s / 90s / 150s` — Zero Outdoor Timer `/say`):** Added cancellable `30s`, `90s`, and `150s` nudges on the persistent `Cozy Sleeping Bag Down! (X/5)` toast (`ERR-054`) that pre-load a fresh random shout from `HOST_INVITE_LINES` (`1,000` lines), softly highlight `[Invite for Snuggies (/s)]`, and show a crisp Raid Warning cue so 1 click fires `/s` cleanly with zero taint.
- **Automated `/party` Joke Cadence (Full `0–180s` & Refresh `0–60s`):** Preserves event-driven `60s` (`1/3`), `120s` (`2/3`), and `180s` (`3/3`) `/p` jokes and adds automatic Refresh Camp (`0–60s`) detection when sitting at `3/3` (`< 115m` remaining) with cancellable `15s` and `45s` `/p` jokes plus completion detection on `UNIT_AURA` duration jump (`>= 116m`). Pending timers cancel immediately on early exit, party leave, or death.
- **Mode A — Zero-Popup Auto Guest Checkout (`autoLeaveWhenRested`, default ON, `/snuggies autoleave`):** On `3/3` or `60s` refresh completion, Guests automatically send a `/p` farewell joke (`CHEEKY_LEAVE_LINES`), wait `1.75s` for chat delivery, call `C_PartyInfo.LeaveParty()`, and receive a crisp Raid Warning stand cue (`"Tap Space/W to stand & roll!"`). **Hard `FU-084` Host Guard:** Hosts send a `HOST_LEAVE_LINES` wrap-up joke + Raid Warning and **NEVER** auto-leave while hosting. Added `/snuggies raidwarn` toggle and updated Settings UI & `/snuggies status`.

## 1.0.5 (2026-12-09 — Host Invite Toast Stays Up Until Dismissed or 5/5 Full — ERR-054)

- **Fixed Host Invite Toast Vanishing When First Camper Joins (`ERR-054`):**
  - Root cause: `GROUP_ROSTER_UPDATE` and `EvaluatePlayerBuffs()` previously dismissed `"host"` toasts whenever `HasOpenPartySlot()` returned `false` (which fired on the initial `0 -> 2` WoW `1.60.1` party-formation tick before `UnitIsGroupLeader("player")` resolved, or for non-leader bag owners), and `InvitePlayerForSnuggies` / redirect toasts could overwrite the live `(X/5)` Host Invite toast.
  - Added `S:SyncHostInviteToast()` and `S:DismissHostToast()`: the `Cozy Sleeping Bag Down! (X/5)` Host Invite toast now stays visible across `1/5 -> 2/5 -> 3/5 -> 4/5` joins, updating the live party count in place while `[Invite for Snuggies (/s)]` rotates through all `1,000` `HOST_INVITE_LINES` on every click.
  - Auto-hides **ONLY** when the party reaches **`5/5` full** (printing `"Snuggies camp is full (5/5)!"`), when the player explicitly clicks **`X`** or **`[Snooze 15m]`** (setting `_hostToastDismissed` + 15m snooze), or on death/ghost (`ERR-045` Res/Release Spirit yield). Clicking `Host Mode ON` keeps the Host Invite toast open instead of hiding it.
- **All Safeguards Preserved:** Guest `"refresh"` / `"ask"` toasts still auto-hide immediately upon joining a group or sitting resting (`ERR-048`), and `ERR-045` (`HIGH` strata), `ERR-050` (`SetToplevel(true)`), `ERR-051`/`ERR-052`, `FU-084`, `FU-085`, and `FU-087` remain 100% intact. 100% SHA-256 byte-identical companion mirror synced to `WOWEngine`.

## 1.0.4 (2026-12-09 — Full Stable Release — WoW: Forever 1.60.1 / Interface 16001)

Promotes all verified `1.0.4-beta.1` (`FU-087`) upgrades into **Snuggies `v1.0.4` Full Stable** (Dec 9 morning audit confirmed `0` Snuggies errors; 100% Blizzard TOS-compliant, Horde & Alliance identical, zero `/run` or `/script`, 100% SHA-256 byte-identical `WOWEngine` companion sync):

- **1,000 Unique Fun Host Invite `/s` Shouts (`HOST_INVITE_LINES` in `SnuggiesJokes.lua`, `FU-087`):** Expanded the Lua 5.1-safe WoW: Forever (`1.60.1`) joke bank to **4,500 total unique lines** (`0` duplicates, `<= 191` chars, Gate-6 clean with zero non-Forever bleed, Horde & Alliance identical). Every Host Invite line blends cozy campfire/sleeping-bag/Forever-zone/tavern humor with a clear whisper-for-invite CTA (`whisper me`, `pst me`, `whisper for`, `pst for`) that reliably triggers Host Auto-Invite for strangers while keeping fellow hosts excluded.
- **Non-Repeating Fisher-Yates Shuffle-Bag Wired Everywhere Hosts Shout (`Snuggies.lua`):** Wired `S:NextHostInviteLine()` across `ShowHostInviteToast` (`Invite for Snuggies (/s)` rotates live on every click), `InvitePlayerForSnuggies` (`Shout Host Invite (/s)`), and the Main Hub `/s` button (flips cleanly to `Host (/s)` when Host Mode is active).
- **Instant Preview & Full `v1.0.3` Reliability Preserved:** Preview lines anytime via **`/snuggies joke hostinvite`** (all 8 pools via `/snuggies joke`). Keeps all verified `v1.0.3` auto Stack 1–3 `/p` jokes, auto post-Stack-3 Host Wrap-Up / Guest Leave `/p` jokes (zero popups), `[Snooze 15m]` + `X` close fix on `<= 60m` toasts, `ERR-045` (`HIGH` strata below Blizzard `DIALOG` Res/Release Spirit), `ERR-050` (`SetToplevel(true)` zero-bleed Z-order), `ERR-051`, and `FU-084` (`PvP` mismatch advisory + bag-owner leave guard) 100% intact.

## 1.0.4-beta.1 (2026-12-09 — 1,000 Unique Fun Host Invite `/s` Messages — FU-087)

- **1,000 Unique Fun Host Invite `/s` Shouts (`HOST_INVITE_LINES` in `SnuggiesJokes.lua`, `FU-087`):** Expanded the Lua 5.1-safe WoW: Forever (`1.60.1`) joke bank to **4,500 total unique lines** (`0` duplicates, `<= 191` chars, Gate-6 clean with zero non-Forever bleed, Horde & Alliance identical). Every single Host Invite line mixes cozy campfire/sleeping-bag/Forever-zone/tavern humor with a clear whisper-for-invite CTA (`whisper me`, `pst me`, `whisper for`, `pst for`) that triggers auto-invite for strangers while auto-excluding fellow Snuggies hosts!
- **Non-Repeating Shuffle-Bag Wired Everywhere Hosts Shout (`Snuggies.lua`):** Replaced the static Host `/s` shout with `S:NextHostInviteLine()` across `ShowHostInviteToast` (`Invite for Snuggies (/s)` rotates live on every click!), `InvitePlayerForSnuggies` (`Shout Host Invite (/s)`), and the Main Hub `/s` button (dynamically flips to `Host (/s)` when Host Mode is active!).
- **New Preview Command:** Test random lines anytime with **`/snuggies joke hostinvite`** (or inspect all 8 pools via `/snuggies joke`). All `v1.0.3` auto Stack 1–3, auto post-Stack-3 wrap-up, and `[Snooze 15m]` / `X` close fixes remain 100% intact.

## 1.0.3 (2026-12-09 — Dec 9 WoW: Forever Raid Launch)

- **Automatic Cozy Stack 1/2/3 Jokes in `/p` (No Popup Window):** Gaining Cozy Stack **1/3**, **2/3**, or **3/3** now fires **1** deduped joke directly to `"PARTY"` (`SendChatMessage(line, "PARTY")` — 100% Blizzard `1.60.1` TOS-safe, non-hardware-protected) with zero toast popup clutter! Solo players get a clean local chat line (never calling unprotected open-world `"SAY"`), and the feature remains toggleable via `restedStackJokes` in Settings.
- **Automatic Post-Stack-3 Host Wrap-Up / Guest Farewell Joke in `/p` (No Popup Window):** `2.5s` after gaining Stack 3/3, Snuggies automatically posts **1** unique wrap-up joke in `"PARTY"` (`HOST_LEAVE_LINES` for Hosts reminding guests to finish their stacks and head out; `CHEEKY_LEAVE_LINES` for Guests thanking the host) — strictly once per camp session, never auto-kicking or force-leaving the Host, and eliminating all automatic farewell/turnover popup windows on Stack 3 or leaving party.
- **Restored `[Snooze 15m]` Button & Fixed `X` Close on `<= 60m` Refresh/Host Toast:** Added a dedicated 3rd `[Snooze 15m]` button alongside `[Host a Snuggie!]` and `[Ask Instead (/s)]` (clean `468px` 3-button layout, zero overlap/clipping) and wired the toast `X` close button to trigger the same 15-minute snooze (`snoozeUntil = time() + 900`) so `<= 60m` buff checks never immediately re-open a dismissed prompt.
- **Dec 9 WoW: Forever Raid Launch Readiness (`Interface 16001`):** Preserves `ERR-045` (`HIGH` strata below Blizzard `DIALOG` `StaticPopup1`) & `ERR-050` (`SetToplevel(true)` zero-bleed Z-order); ready for 100% SHA-256 companion mirror into `WOWEngine v1.60.24` when greenlit.

## 1.0.2 (2026-12-07 — Full Stable Release — WoW: Forever 1.60.1 / Interface 16001)

Promotes all verified `1.0.2-beta.1` through `1.0.2-beta.3` enhancements and live QA fixes into **Snuggies `v1.0.2` Full Stable** (100% Blizzard TOS-compliant, Horde & Alliance identical, zero `/run` or `/script`, 100% byte-identical `WOWEngine` sync):

- **Host Wrap-Up Joke Pool & Reliable Host Detection (`ERR-051`):**
  - Expanded `SnuggiesJokes.lua` to **3,500 unique WoW: Forever lines** (`7 Lua 5.1-chunked pools × 500`, zero duplicates) with a dedicated **500-line `HOST_LEAVE_LINES` Host Wrap-Up pool** (zero guest `"thanks for the invite"` phrasing!) playfully reminding campers to finish their 3/3 Cozy stacks and head out whenever cozy.
  - Added persistent session host tracking (`S.hostedCurrentGroup` + `S:IsCurrentGroupHost()`) so a host is never mistaken for a guest on Stack 3/3 (`Host Wrap-Up (/p)`), Leave Party, or Farewell toasts even after `bagDownUntil` expires, plus `/snuggies joke hostleave` preview.
- **Zero-Bleed Window & Toast Z-Order Fix (`ERR-050`):**
  - Removed hardcoded `SetFrameLevel(30)` on `SnuggiesToastFrame` and enabled `SetToplevel(true)` + `Raise()` on show for both `SnuggiesToastFrame` and `SnuggiesMainFrame` so close (`X`) buttons never bleed across sibling `HIGH`-strata windows, while strictly preserving `ERR-045` (`HIGH` strata below Blizzard's `DIALOG` `StaticPopup1` Resurrection/Release Spirit popup).
- **Advisory Camp Party PvP Flag Mismatch Warning & Non-Leader Bag-Owner Leave Guard (`FU-084`):**
  - Added lightweight 180s-debounced advisory `S:CheckCampPvPMismatch()` checking `GetPVPDesired()` and `UnitIsPVP("player") ~= UnitIsPVP("party1..4")` across Horde & Alliance parties (strictly advisory, zero `SetPVP()` calls) guiding players to keep Player vs. Player on **`Disabled`** *(the default setting — even on PvP servers!)* via portrait right-click or `/pvp`, plus `pvpMismatchWarning` toggle, Hub status indicator, and `/snuggies pvp`.
  - Protected non-leaders with their own Cozy Sleeping Bag down (`time() <= bagDownUntil`) from ever seeing the 3/3 guest `"Leave Party"` nudge before guests finish resting.

## 1.0.2-beta.3 (2026-12-07 — Host Wrap-Up / Goodbye Joke Pool & Reliable Host Detection)

- **Dedicated 500-Line Host Wrap-Up / Goodbye Joke Pool (`HOST_LEAVE_LINES` in `SnuggiesJokes.lua`):** Expanded the Lua 5.1-safe WoW: Forever joke bank to **3,500 unique lines** (`7 pools × 500`, zero duplicates, Horde & Alliance identical) with 500 host-perspective wrap-up jokes (zero guest `"thanks for the invite"` phrasing!) playfully telling campers the host is fully toasted / wrapping up camp and to finish their 3/3 Cozy stacks and head out whenever cozy.
- **Reliable Session Host Detection (`S.hostedCurrentGroup` + `S:IsCurrentGroupHost()`):** Marks the player as Host whenever placing a Cozy Sleeping Bag, arming Host Mode (`ArmBagDown`), inviting a camper, or leading a Snuggies group — resetting only after leaving the group (and capturing `wasHost` before reset!). A host is never mistaken for a guest even after `bagDownUntil` expires.
- **Host-Aware Stack 3/3, Leave & Farewell Flows (`Snuggies.lua`):**
  - Hosts hitting Stack 3/3 in a party get a **`Host Wrap-Up (/p)`** button (never prompting the host to abandon guests or thanking guests for an invite!).
  - Host leave/farewell toasts use **`HOST_LEAVE_LINES`** with **`Host Wrap-Up Joke (/s)`** / **`Host Wrap-Up (/p)`** (preserving `FU-084` protection so hosts aren't auto-left while their sleeping bag is still actively down).
  - Guest thank-you & leave flows remain 100% intact for non-host guests. Preview host wrap-up lines anytime with `/snuggies joke hostleave`!

## 1.0.2-beta.2 (2026-12-07 — Zero-Bleed Window & Toast Z-Order Fix — ERR-050)

- **Zero-Bleed Window & Close-Button (`X`) Z-Order Fix (`ERR-050`):**
  - Removed hardcoded `SetFrameLevel(30)` on `SnuggiesToastFrame` (`EnsureToastFrame` & `ShowToast`) so its `UIPanelCloseButton` (`X`) can never poke over `SnuggiesMainFrame` or sibling `HIGH`-strata windows.
  - Enabled `SetToplevel(true)` + `Raise()` on show for both `SnuggiesToastFrame` and `SnuggiesMainFrame` so WoW's native window manager cleanly isolates each window and its entire child button subtree when clicked or opened.
  - Strictly preserved `ERR-045` P0 Res-Popup safety: both frames remain in `HIGH` strata (above `MEDIUM` trackers like `WOWEngineSleepingBagFrame`, strictly below Blizzard's `DIALOG` `StaticPopup1` Resurrection/Release Spirit popup).

## 1.0.2-beta.1 (Camp Party PvP Flag Mismatch Warning & Non-Leader Bag-Owner Leave Guard — FU-084)

- **Camp Party PvP Flag Mismatch Warning (`FU-084` Part 1):** Added lightweight, debounced (180s per mismatch signature) `S:CheckCampPvPMismatch()` checking `GetPVPDesired()` (manual PvP toggle forced Enabled) and `UnitIsPVP("player") ~= UnitIsPVP("party1..4")` across Horde & Alliance parties during `EvaluatePlayerBuffs()`, `GROUP_ROSTER_UPDATE`, `UNIT_FACTION`, and `ArmBagDown()`. Strictly advisory (never calls `SetPVP()` automatically): warns players to set Player vs. Player back to `Disabled` (the default setting — even on PvP servers!) via portrait right-click or `/pvp` so everyone can share the Cozy Sleeping Bag. Added Settings toggle `pvpMismatchWarning` (default ON), Hub status strip indicator, and `/snuggies pvp` quick status command.
- **Non-Leader Bag-Owner Leave Guard (`FU-084` Part 2):** Updated `ShowRestedStackJokeToast` and `EvaluatePlayerBuffs` to check `time() > (self.bagDownUntil or 0)` alongside `not UnitIsGroupLeader("player")` so a non-leader who placed their own Cozy Sleeping Bag is never prompted with `"Leave Party"` before guests finish resting.

## 1.0.1 (Full Stable Release — WoW: Forever 1.60.1 / Interface 16001)

Welcome to **Snuggies `v1.0.1` Stable** by **IllusoryBias**, built exclusively for **World of Warcraft: Forever (`1.60.1` / `Interface 16001`)**! This release promotes all verified `1.0.1-beta.1` through `1.0.1-beta.5` upgrades into one rock-solid, 100% Blizzard TOS-compliant full release:

- **3,000-Line WoW: Forever (`1.60.1`) Joke Bank (`SnuggiesJokes.lua`, `FU-079`):** Dedicated, Lua 5.1-safe chunked joke bank (`6 pools × 500 unique lines`, zero duplicates, zero Retail/TBC/WotLK bleed, non-repeating Fisher-Yates shuffle bags):
  - `500` Humorous Campfire / Sleeping Bag `/say` Ask Lines
  - `500` Cheeky Invite Thank-You `/say` Lines (`Say Thanks (/s)` toast on joining a Snuggies party + `Thanks in /p` + `/snuggies thanks`)
  - `500` Cheeky Party-Leave Farewell Lines (zero-taint `SecureActionButtonTemplate` `Wave Bye & Leave (/s)` + post-leave goodbye toast + `/snuggies leave`)
  - **3-Tier Well-Rested / Cozy Stack Point Sayings (`1,500` lines):** `500` lines for **Stack 1/3**, `500` for **Stack 2/3**, and `500` for **Final Stack 3/3** — test any tier instantly via `/snuggies joke [1|2|3|ask|thanks|leave]`!
- **Default `"Host a Snuggie!"` Prompt When Cozy Sleeping Bag Is Ready (`FU-083`):** Automatically checks verified Cozy Sleeping Bag (`211527`) ownership & cooldown — defaults the refresh toast to 1-click hardware-safe **`Host a Snuggie!`** (`/use item:211527` + auto-arms 5m Host Mode) with **`Ask Instead (/s)`** secondary, and shows `(Bag CD: Xm)` when cooling down.
- **Improved Host Shout & Whisper Auto-Invite:** Host `/say` shouts now announce **`"Join me for some snuggies -- whisper for invite!"`**, paired with hardened `CHAT_MSG_WHISPER` auto-invite matching (`inv`, `invite`, `snuggie`, `snuggies`, `bag`, `camp`, `tent`, etc.) and an upgraded O(1) dictionary/thesaurus request classifier + performance pass (`FU-068` / `FU-069`).
- **Tent XP% Buff Tracking & Smart Missing-Buff Ask (`FU-070`):** Safe aura-name + scan-tooltip detection (zero unverified spell IDs) tracks **Campfire**, **Sleeping Bag (`X/3`)**, and **Tent (`+X% XP`)** in the Hub status strip, `/snuggies status`, and `/snuggies buffs` — automatically appending detected buffs and asking for missing buffs based on open party slots (e.g., `"anyone got a tent?"`).
- **Non-Leader Suggest Invite to Group Leader (`FU-080`):** Hard-guarded against unauthorized `InviteUnit()` calls — non-leaders get a 1-click **`Ask Leader to Invite <Name>`** (`/p` + addon-comm `SUGGEST`) and **`Whisper Leader`** toast, plus `/snuggies suggest <PlayerName>`.
- **Live QA Hardening & P0 Res-Popup Safety (`ERR-045` / `ERR-048` / `ERR-049`):**
  - Immediately hides and suppresses Ask/Refresh toasts on joining a group (`GROUP_ROSTER_UPDATE`), resting (`IsResting()` / `PLAYER_UPDATE_RESTING`), entering a sleeping bag, or gaining stacks.
  - Strictly gates Cozy Stack 1/2/3 celebrations on verified present buff + active resting/camp + single-step increment (`0->1`, `1->2`, `2->3`) + fresh/refreshed duration (never fires on low timers or reload/zoning flicker).
  - Smart-docks `SnuggiesToastFrame` cleanly below `WOWEngineSleepingBagFrame` (default `TOP, 0, -245`) on `HIGH` strata level `30` (strictly below Blizzard's `DIALOG` `StaticPopup1` Resurrection/Release Spirit popup) and auto-hides on `UnitIsDeadOrGhost("player")` / `PLAYER_DEAD`.

## 1.0.1-beta.5 (Default "Host a Snuggie!" Refresh Prompt When Sleeping Bag Is Ready — FU-083)

- **Smart "Host a Snuggie!" Default Refresh Prompt (`FU-083`):** Added `S:IsSleepingBagReadyToHost()` to check verified **Cozy Sleeping Bag** (`itemID = 211527`) bag ownership (`GetItemCount(211527, false) > 0`) and cooldown (`C_Container.GetItemCooldown` / `GetItemCooldown`).
  - When your Cozy Sleeping Bag is owned and off cooldown, the refresh toast defaults to **`Host a Snuggie!`** (`SecureActionButtonTemplate` native `/use item:211527` — 100% hardware-safe, zero `/run` or `/script`, zero `ADDON_ACTION_BLOCKED` taint — automatically arming 5-minute Host Mode in `PostClick`), with a secondary **`Ask Instead (/s)`** button if you want to save your cooldown.
  - When you don't own the bag or it's on cooldown, the toast defaults to **`Ask for Snuggies (/s)`** and cleanly displays **`(Bag CD: Xm)`** in the subtitle when cooling down.
  - Added `/snuggies demo host` and `/snuggies demo ask` previews alongside `/snuggies demo` (which reflects your live bag readiness).

## 1.0.1-beta.4 (Post-Invite Refresh Auto-Hide, Resting+Buff Gate on Cozy Stack Sayings & P0 Res-Popup Safety)

- **Post-Invite & Resting Refresh Toast Auto-Hide:** Immediately hides and suppresses `"Ask for Snuggies (/s)"` refresh toasts (`S:HideRefreshToast()`) the moment you join a party (`GROUP_ROSTER_UPDATE`), start resting (`PLAYER_UPDATE_RESTING` / `IsResting()`), enter a sleeping bag, or gain a stack — never re-popping an invite-request toast while you are already grouped!
- **Strict Resting + Present-Buff Gate on Cozy Stack 1/2/3 Sayings:** Cozy Stack point celebrations (`0->1`, `1->2`, `2->3`) now require ALL of: (1) a verified present Cozy/Sleeping Bag buff on `"player"`, (2) active resting or camp proximity (`inBag`, `hasCampfire`, or `IsResting()`), (3) a strict single-step stack increment (`prevStacks + 1` — eliminating bogus `0->3` triggers on reload/zoning/aura flicker via `PLAYER_ENTERING_WORLD` baseline reset), and (4) fresh/refreshed buff duration (`>= 60m` or `expirationTime` jumping forward `> 30s` — never firing when a timer gets low with no refresh occurring!).
- **P0 Res-Popup Safety Guard:** Lowered `SnuggiesToastFrame` strata to `HIGH` (level `30`, removing `SetToplevel`/`Raise` over `DIALOG`) so it floats cleanly above `MEDIUM` trackers (`WOWEngineSleepingBagFrame`) while staying strictly below Blizzard's `DIALOG` `StaticPopup1` Resurrection/Release Spirit popup; added `UnitIsDeadOrGhost("player")` checks to `IsAutoPaused()`, `ShowToast()`, `EvaluatePlayerBuffs()`, and `PLAYER_DEAD` to auto-hide any Snuggies toast on death.

## 1.0.1-beta.3 (3,000-Line 500-Per-Tier Joke Bank, 3-Tier Cozy Stack Sayings & Non-Leader Invite Suggest — FU-079 / FU-080)

- **3,000-Line WoW: Forever (`1.60.1`) Joke Bank (`SnuggiesJokes.lua`, `FU-079`):** Moved joke pools into a dedicated, Lua 5.1-safe chunked data file (`100`-line helper chunks per pool, single-instance guarded via `_G.SnuggiesJokesLoaded`) containing **500 unique lines per pool (`3,000` total, zero duplicates, zero Retail/TBC/WotLK bleed)**:
  - `CHEEKY_ASK_LINES` (`500` unique campfire / sleeping bag asks)
  - `CHEEKY_THANK_LINES` (`500` unique cheeky invite thank-you lines)
  - `CHEEKY_LEAVE_LINES` (`500` unique cheeky party-leave farewells)
  - `RESTED_POINT1_LINES` (`500` unique sayings when gaining **Stack 1/3**)
  - `RESTED_POINT2_LINES` (`500` unique sayings when gaining **Stack 2/3**)
  - `RESTED_POINT3_LINES` (`500` unique sayings when hitting **Final Stack 3/3**)
- **3-Tier Well-Rested / Cozy Stack Point Transitions (`0->1`, `1->2`, `2->3`):** Tracks live stack gains (guarded against false triggers on login) and pops a hardware-compliant 1-click **`SecureActionButtonTemplate`** **`Say Cozy Joke (X/3) (/s)`** toast outdoors (with live `(Sent #N)` rotation + `/p` or `Leave Party` secondary action, zero `ADDON_ACTION_BLOCKED` taint), or safe direct `/say` inside instances. Test any pool instantly via **`/snuggies joke [1|2|3|ask|thanks|leave]`**!
- **Non-Leader Suggest Invite to Group Leader (`FU-080`):** Hard-guarded `InvitePlayerForSnuggies` so non-leaders NEVER call unauthorized `InviteUnit()`. Upgraded the non-leader toast to **`Ask Leader to Invite <Name>`** (sends friendly `/p` request naming the active leader + addon-comm `SUGGEST`) with a secondary **`Whisper Leader`** option, plus **`/snuggies suggest <PlayerName>`**.

## 1.0.1-beta.2 (100 Cheeky Invite-Thank `/say` Lines, Tent XP% Smart Buff-Ask & Cheeky Party-Leave Farewells — FU-070)

- **100 Distinct Cheeky Invite-Thank `/say` Lines (`CHEEKY_THANK_LINES`):** Added 100 playful, non-repeating WoW: Forever / campfire / sleeping-bag / Towelie-vibe thank-you lines backed by a zero-allocation Fisher-Yates shuffle bag (`S:NextCheekyThankLine()`). Automatically pops a hardware-compliant 1-click **`Say Thanks (/s)`** (`SecureActionButtonTemplate`, zero `ADDON_ACTION_BLOCKED` taint) + **`Thanks in /p`** toast when joining a Snuggies party, plus `/snuggies thanks` (`ty`) and a Main Hub **Thanks** button.
- **Tent XP% Buff Tracking & Smart Missing-Buff Ask:** Added safe aura-name + hidden scan-tooltip (`SnuggiesBuffScanTip` / `C_TooltipInfo`) Tent XP% detection with **zero hardcoded unverified spell IDs**. Displays live Campfire, Tent XP% (`+X% XP`), and Sleeping Bag stacks in the Hub status strip, `/snuggies status`, and `/snuggies buffs`. Automatically appends detected buffs and asks for missing buffs based on open party slots (e.g., `"Got Campfire + Sleeping Bag (2/3) -- anyone got a tent? (2 open slots!)"`, toggleable via `smartBuffAskOnThanks`).
- **Cheeky Party-Leave Messages (Zero Taint):** Added 30 non-repeating cheeky farewell lines (`CHEEKY_LEAVE_LINES`). Upgraded the 3/3 turnover toast & `/snuggies leave` (`bye`) button to `SecureActionButtonTemplate` **`Wave Bye & Leave (/s)`** (fires native `/say` farewell first, then cleanly calls `LeaveParty()` in `PostClick` with zero taint), plus an optional 1-click **`Say Goodbye (/s)`** toast if you leave a Snuggies camp party via Blizzard's default UI.

## 1.0.1-beta.1 (100 WoW: Forever Humorous Asks, O(1) Dictionary/Thesaurus Matcher & Performance Pass — FU-068 / FU-069)

- **100 Unique WoW: Forever–Themed Humorous `/say` Ask Lines (`FU-069`):** Added `HUMOROUS_ASK_LINES` (100 distinct Azeroth/Forever 1.60.1 lore jokes — Barrens chat, Mankrik's wife, Kobolds, Murlocs, Hogger, Defias Pillagers, Stitches, Crossroads, Molten Core warmth, Onyxia wipes, Zephras Isle, Thoradin's Wall, and more) powered by a non-repeating Fisher-Yates shuffle bag (`S:NextHumorousAskLine()`). Every click on the persistent toast **Ask for Snuggies (/s)** button (or Hub **Ask (/s)** button) rotates cleanly out of combat to a fresh line while keeping the toast open with `(Sent #N)` feedback. Includes a Settings toggle (`useHumorousAskLines`, default ON) to switch between the 100 rotating lines and classic `"Snuggies invite please!"`.
- **O(1) Dictionary & Thesaurus Host Request Processor (`FU-068` / `FU-069`):** Upgraded `ClassifySnuggiesChat` to a single-pass, zero-table-allocation O(1) token/bigram/trigram hash-set engine covering all 100 humorous ask lines plus rich Tier 1 sleep/cuddle/blanket/slumber synonyms and Tier 2 campfire/tent/rested/warmth topics + request intent, while keeping rock-solid false-positive exclusions for host shouts, dungeon/raid LFG, trade spam, and post-buff thank-yous.
- **Full Lua Performance Optimization Pass (`FU-068`):**
  - Localized hot Lua stdlib & WoW API globals (`pairs`, `ipairs`, `str_lower`, `str_find`, `str_gmatch`, `str_gsub`, `math_*`, `time`, `GetTime`, `InCombatLockdown`, etc.).
  - Added O(1) early-exit at the top of `HandleChatMessage` (skips all string work when neither Host Mode nor Group Suggest mode is active).
  - Debounced player `UNIT_AURA` bursts by `0.25s`, cached backdrop spec tables in `ApplyBackdrop` to eliminate redundant table allocations/repaints, hoisted aura lookup functions outside the `ScanUnitBuffs` loop, and skipped rebuilding Leaderboard/Graph rows when `mainFrame` is hidden.

## 1.0.0 (Full Release — WoW: Forever 1.60.1)

Welcome to the official **v1.0.0 Full Release** of **Snuggies** by IllusoryBias, built exclusively for **World of Warcraft: Forever (`1.60.1` / `Interface 16001`)**!

### Highlights
- **Smart Campfire, Cozy Sleeping Bag & 60-Minute Refresh Detection:** Tracks `Cozy Fire`, Camp Tents, Cozy Sleeping Bag (`211527`) `Well-Rested` stacks (`0–3`, spell `429959`), active sleeping bag tracking (`429960`), and Bonus XP buffs on a lightweight 15-second duration ticker. Stays silent when covered (`3/3` stacks + Bonus XP buff or `>= 60m` remaining), and alerts you automatically when `3/3` stacks drop below `60` minutes without Bonus XP (or when `< 3` stacks at camp).
- **Multi-Click Persistent Toasts (`SecureActionButtonTemplate`):** Movable, dual-themed toasts with hardware-compliant 1-click `/say` buttons (`RegisterForClicks("AnyDown", "AnyUp")`, `useOnKeyDown = false`) that stay open with subtle `(Sent #N)` title feedback so you can re-click anytime, plus `X` close, 15-minute Snooze, and smart auto-hide once buffed, inside a bag, joined a party, or party hits `5/5`.
- **Automatic Cozy Sleeping Bag Placement Detection:** Detects `Unroll Bag` (`429961`), dynamic `C_Item.GetItemSpell(211527)`, and Item `211527` cooldown start to auto-arm 5-minute Host Mode and immediately pop the Host Invite toast (solo or party leader, even when a tent or 3/3 buff is active).
- **Robust Natural-Language Auto-Invite Classifier (`/snuggies testphrase`):** Understands `snuggies`, `cuddle*`, `snuggle*`, `spoon*`, `blanket`, `nap time`, `slumber`, `sleeping bag`, `cozy fire`, `tent`, `xp buff`, `well-rested`, and short whisper asks (`inv`, `bag?`, `buff?`) while filtering out host announcements, trade/dungeon LFG spam, and polite exits (`thanks`, `3/3`, `leaving`). Includes an optional strict `"snuggies"`-only playful redirect mode and live `/snuggies testphrase <message>` tester.
- **Party Leader Host, Non-Leader Suggest Invite & 3/3 Turnover Prompt:** Automatically invites campers with jitter + multi-host `CLAIM` deduplication and welcome whispers; offers 1-click **Suggest Invite to Leader** (`SUGGEST` addon-comm + party/whisper) for non-leaders and a friendly **Leave Party** turnover toast when guests hit `3/3` stacks.
- **Peer-Synced Horde & Alliance Leaderboards + Visual Stats Graph:** Tracks Horde Leaders, Alliance Leaders, Combined rankings, faction crowns, and a pure-Lua 2-hour activity bar chart via `C_ChatInfo.SendAddonMessage` (`PARTY`/`RAID`/`GUILD`/optional `SnuggiesNet`) with **IllusoryBias Navy & Gold** and **Standard WoW** dual themes.
- **100% Free, Blizzard TOS-Compliant & Zero-Conflict WOWEngine Integration:** Native slash commands only (`/snuggies`, `/snug`, `/snuggies toggle`, `/snuggies ask`, `/snuggies down`, `/snuggies status`, `/snuggies testphrase`, `/snuggies theme`, `/snuggies demo`), zero `/run` or `/script` macros, zero runtime HTTP, and automatic single-instance sharing (`_G.SnuggiesLoaded`) alongside `WOWEngine`.

## 1.0.0-beta.8 (Persistent Toast After /s Click & Smart Auto-Hide — FU-062)

- **Keep Snuggies Toast Open After Clicking `/s` (`FU-062`):** Removed the 50ms auto-hide from `SnuggiesToastSecureBtn`'s `PostClick` hook so the toast stays open after clicking **Ask for Snuggies (/s)** or Host **Invite for Snuggies (/s)** — players can re-click anytime if nobody invited them yet, with subtle non-intrusive `(Sent #N)` title feedback on each release click (100% combat-safe & Blizzard TOS-compliant).
- **Smart Auto-Hide Only When No Longer Needed:** The Ask/Refresh toast now auto-dismisses cleanly when you receive your full buff (`isFullyCovered`), enter a Cozy Sleeping Bag (solo or in party), join a party (`GROUP_ROSTER_UPDATE`), or click `X` / `Snooze 15m` / `Dismiss`; the Host Invite toast live-updates its `(N/5)` party count and auto-dismisses cleanly when the party hits `5/5` full.

## 1.0.0-beta.7 (Robust Cuddle / Sleeping Bag / Tent Buff Language Classifier — FU-061)

- **Robust Natural-Language Request Classifier (`FU-061`):** Replaced narrow keyword matching with a full normalized intent + topic classifier (`ClassifySnuggiesChat`) across `/say`, `/yell`, and `/whisper` (plus case-insensitive self-filtering):
  - **Tier 1 (Direct Snuggies & Cuddle Keywords):** Matches `snuggies`, `snuggie`, `snuggy`, `snuggs`, `snug`/`snugs`, `snuggle*`, `cuddle*`, `spoon`/`spooning`, `blanket`, `nap time`/`naptime`, `slumber`, and elongated repeats (`cuuuddlesss`, `snugggiesss`).
  - **Tier 2 (Sleeping Bag / Tent / Camp / Rested Buff Topics + Intent):** Matches `sleeping bag`, `sleep bag`, `cozy bag`, `cozy fire`, `campfire`, `tent`, `xp buff`/`exp buff`, `well-rested`/`rested`, `bag/camp/tent/buff inv`, `stacks`, and `refresh` when paired with invite/join intent, `?`, or short standalone asks (<= 4 words), plus short whisper asks (`inv`, `bag?`, `buff?`, `cuddle`).
  - **Smart False-Positive Exclusions:** Automatically ignores host/offering announcements (`join me`, `bag down`, `free snuggies`, `hosting`), trade/dungeon LFG spam (`WTB`/`WTS`/`LFM`, `LF tank/heal/dps`, classic dungeon/raid tags), post-buff exits (`thanks`, `thx`, `ty`, `3/3`, `leaving`, `full`), and casual compliments (`nice tent`).
- **Auto-Invite All Requests Default + Strict Toggle:** Defaults `autoInviteAllRequests = true` so cuddle, sleeping bag, tent, and rested buff seekers are invited automatically in Host Mode (and surfaced for Leader Invite / Non-Leader Suggest Invite in groups), with a Settings checkbox to opt into strict `"snuggies"`-only redirect teasing.
- **New `/snuggies testphrase <message>` Command:** 100% pure-Lua live tester prints the exact `/s` and `/w` classifier verdict (`INVITE`, `REDIRECT`, or `IGNORE` + matched tier/reason) right in chat.

## 1.0.0-beta.6 (Refresh Duration Timer, Cozy Sleeping Bag Cast/Cooldown Detection & Secure /s Hardening — ERR-034 / ERR-037 / ERR-038)

- **Hardened Secure `/say` Toast & Hub Buttons (`ERR-034` / `ERR-037`):** Upgraded `SnuggiesToastSecureBtn` to `HookScript("PostClick")` with a 50ms post-release deferred hide alongside `RegisterForClicks("AnyDown", "AnyUp")`, `useOnKeyDown = false`, and `type1`/`macrotext1` attributes so native `/say` executes reliably regardless of `ActionButtonUseKeyDown`.
- **Fixed Missing Refresh Toast on Expiring 3/3 Stacks without Bonus XP (`ERR-037`):** Added a lightweight 15-second periodic buff-duration ticker (so ticking below 60 minutes triggers even without a `UNIT_AURA` event), added WoW: Forever `Well-Rested` (`429959`) and tracking aura (`429960`) spell IDs, stopped requiring `Cozy Fire` or `Host Mode OFF` when 3/3 stacks have `< 60m` remaining with no Bonus XP buff, and included exact minutes remaining in the refresh toast body.
- **Fixed Missing Host Invite Toast When Placing Cozy Sleeping Bag (`ERR-038`):** Fixed `UNIT_SPELLCAST_SUCCEEDED` spell detection to match `Unroll Bag` (`429961`), `429958`, dynamic `C_Item.GetItemSpell(211527)` resolution, AND added a debounced `BAG_UPDATE_COOLDOWN` Item `211527` fallback; added `ShowHostInviteToast(true)` so placing a Cozy Sleeping Bag immediately pops the 1-click `/say` Host Invite toast (whether solo or party leader, even when a tent or 3/3 buff is active).
- **Enhanced `/snuggies status`:** Now prints addon version (`v1.0.0-beta.6`), `InBag`, and `BonusXP` status for fast live QA verification.

## 1.0.0-beta.5 (Toast /say KeyDown Fix — ERR-037)

- Fixed silent no-op on toast `/s` buttons and Main Hub `Ask (/s)` button when `ActionButtonUseKeyDown` is enabled (`ERR-037`): added `RegisterForClicks("AnyDown", "AnyUp")`, `useOnKeyDown = false`, `type1`/`macrotext1`, and release-only `PostClick` hide so `/say` always fires cleanly on click.

## 1.0.0-beta.4 (60-Minute No-Bonus-XP Refresh Rule)

- Refined refresh toast threshold (`settingsRev = 2`, default `60` minutes): stays silent when 3/3 `Well-Rested` + Bonus XP buff is active (or `>= 60m` remaining), and pops a refresh toast when no Bonus XP buff is present and 3/3 stacks have `< 60` minutes left (or when stacks `< 3`).

## 1.0.0-beta.3 (3-Stack Suppression & Group Invite / Suggest Mode)

- Fixed hyphenated `"Well-Rested"` aura + Sleeping Bag spell ID matching (`ERR-035`) so the refresh toast never pops when you already have 3/3 stacks and bonus XP buff active.
- Added Group + In-Bag mode switch (`FU-059`): when in a party and in a Cozy Sleeping Bag with open spots, switches the toast from `"Ask for Snuggies (/s)"` to Host Invite for leaders, and offers 1-click **Suggest Invite to Leader** (`SUGGEST` addon-comm + party/whisper fallback) for non-leaders.

## 1.0.0-beta.2 (Toast /s Protected-Action Fix — ERR-034)

- Fixed `ADDON_ACTION_BLOCKED` error when clicking `"Ask for Snuggies (/s)"` or host `/s` shout buttons in the open world by upgrading all `/say` toast buttons and the Main Hub `Ask (/s)` button to `SecureActionButtonTemplate` with native `/say` `macrotext` and `InCombatLockdown()` guards (zero `/run`, zero `/script`, zero insecure open-world `SendChatMessage(..., "SAY")`).
- Routed `/snuggies ask` outdoors safely to the 1-click Secure toast button so typing `/snuggies ask` outside instances never throws a Blizzard protected-action popup.

## 1.0.0-beta.1 (Initial WoW: Forever 1.60.1 Beta Release)

- Target: World of Warcraft: Forever (`1.60.1` / `Interface 16001`) exclusively (CurseForge Project `1854001`).
- Campfire & Cozy Sleeping Bag Detection: Monitors `Cozy Fire`, Sleeping Bag XP buff stacks (`0-3`) and timer, spell casts, and bag ownership.
- Humorous Refresh Toasts: Pops movable, dual-themed campfire refresh reminders with a 1-click hardware-compliant `"Ask for Snuggies (/s)"` button and 15-minute snooze.
- Smart Host Auto-Invite & Replies: Auto-invites campers asking for `"snuggies"` when Host Mode is ON, party has open spots, out of combat, and not listed in LFG; whispers `"Join me for some snuggies!!!"` with an optional 1-click `/s` shout button and multi-host jitter deduplication.
- Playful Derivative Redirect: Whispers `"Ask for snuggies if you want an invite! ;)"` (with 5-minute per-player cooldown) when someone asks for sleeping bag / camp invites without saying `"snuggies"`.
- 3/3 Stack Turnover Toast: Friendly reminder when guests reach 3/3 stacks to keep camp spots rotating smoothly.
- Peer-Synced Horde & Alliance Leaderboard + Visual Stats Graph: Tracks Horde Leaders, Alliance Leaders, Combined rankings, faction crowns, and a pure-Lua 7-day / hourly stats graph with IllusoryBias Navy & Gold and Standard WoW dual themes.
- 100% Blizzard TOS-Compliant Native Slash Macros: `/snuggies toggle`, `/snuggies ask`, `/snuggies down`, `/snuggies`, `/snuggies status`, `/snuggies theme`, `/snuggies demo` (zero `/run`, zero `/script`, zero runtime HTTP).
- Zero-Conflict WOWEngine Integration: Shares `_G.Snuggies` and live theme switching seamlessly when installed alongside `WOWEngine`.
