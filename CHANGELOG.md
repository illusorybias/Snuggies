# Changelog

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
