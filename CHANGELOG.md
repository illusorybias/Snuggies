# Changelog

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
