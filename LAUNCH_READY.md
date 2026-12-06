# Snuggies `v1.0.0` — Release-Train Gate Audit & 5-Minute CurseForge Launch Runbook

- **Addon:** `Snuggies` (Standalone CurseForge Addon + Zero-Conflict `WOWEngine` Companion)
- **Target Client:** World of Warcraft: Forever (`1.60.1` / `Interface 16001`) **EXCLUSIVELY**
- **CurseForge Project:** ID `1854001` — `https://www.curseforge.com/wow/addons/snuggies`
- **GitHub Repository:** `https://github.com/illusorybias/Snuggies` (`main` @ `af85564`, latest tag `v1.0.0-beta.8`)
- **Audit Date:** 2026-12-06 | **Release Planner:** Stan Marsh (`stan`) with Towelie (`towelie`) & Wendy (`wendy`)
- **Companion Docs:**
  - `LAUNCH_COPY.md` — Finalized CurseForge store description & launch social copy (Wendy)
  - `CURSEFORGE_ROLLOUT.md` — Original listing metadata & badge templates
  - `CHANGELOG.md` — Full `v1.0.0-beta.1` → `v1.0.0-beta.8` release history
  - Mr. Mackey Master Tracker V41 (`16iU6MCg5arFllak1QTMmEbHaTOynFlSvKn7Awp4vBJQ`) — `FU-057`, `FU-059`, `FU-061`, `FU-062`, `SHOT-025`, `SHOT-026`

> **Packaging Safety:** `.pkgmeta` excludes `LAUNCH_READY.md`, `LAUNCH_COPY.md`, `CURSEFORGE_ROLLOUT.md`, `README.md`, `CHANGELOG.md`, `.github/*`, and `branding/*` so **only** `Snuggies.toc` and `Snuggies.lua` ever ship inside the CurseForge ZIP.

---

## 1. Release-Train Gate Audit (`v1.0.0-beta.8` → `v1.0.0` Stable)

| # | Release Gate | Status | Verified Evidence & Notes |
| :---: | :--- | :---: | :--- |
| 1 | **Cross-Repo Code Parity (`Snuggies` ↔ `WOWEngine`)** | **PASS** | Byte-identical `Snuggies.lua` (`87,731` bytes) — SHA-256 `FAD3523721BDA7CFC2B1458DD68BD32CBE808E84F743AEFED1B7092C834A5EC4` matches across `C:\Users\gerdt\Github\Snuggies\Snuggies.lua` and `C:\Users\gerdt\Github\WOWEngine\Snuggies.lua`. Single-instance `_G.SnuggiesLoaded` guard intact (`Snuggies.lua:15-31`). Bidirectional `OptionalDeps` verified (`Snuggies.toc`: `OptionalDeps: WOWEngine`; `WOWEngine.toc`: `OptionalDeps: ..., Snuggies` + `Snuggies.lua`). |
| 2 | **Lua Syntax, Balance & TOS Validator** | **PASS** | `python C:\Users\gerdt\Github\WOWEngine\agent\lua_validator.py C:\Users\gerdt\Github\Snuggies` exited `0` (`0` errors). |
| 3 | **Strict WoW: Forever (`Interface 16001`) Lock** | **PASS** | `Snuggies.toc` line 1 declares strictly `## Interface: 16001` with zero Retail/Classic/BCC/Wrath/Cata/Mists flavor headers. Enforced again at CI time in `.github/workflows/release.yml`. |
| 4 | **Blizzard TOS & Hardware-Event Compliance** | **PASS** | 100% free (no paywalls/ads/donations). Zero `/run`, zero `/script`, zero runtime `http://`/`https://` in Lua. Open-world `/say` uses `SecureActionButtonTemplate` native `/say` macro clicks only (`Snuggies.lua:1060-1061` restricts `SendChatMessage(..., "SAY")` strictly to `if inInst`). Automated replies use `WHISPER`/`PARTY` with anti-spam cooldowns (`300s`) and multi-host jitter deduplication (`10s`). |
| 5 | **`.pkgmeta` Exclusions** | **PASS** | Verified `.pkgmeta` (`package-as: Snuggies`, `enable-toc-creation: no`) ignores `.github`, `.github/*`, `.gitignore`, `README.md`, `CHANGELOG.md`, `CURSEFORGE_ROLLOUT.md`, `LAUNCH_READY.md`, `LAUNCH_COPY.md`, `branding`, `branding/*`. |
| 6 | **GitHub Actions Packager Pipeline** | **READY** | `.github/workflows/release.yml` triggers on tag `v*`, enforces `^## Interface:\s*16001\s*$`, and runs `BigWigsMods/packager@v2` with `args: -g 1.60.1` using `secrets.CF_API_KEY` + `secrets.GITHUB_TOKEN`. Pushing clean tag `v1.0.0` (no `-beta` suffix) publishes as a **Release (Stable)** build automatically. |
| 7 | **CurseForge Project ID & Metadata** | **PASS** | `Snuggies.toc` line 9 already wires `## X-Curse-Project-ID: 1854001` (`https://www.curseforge.com/wow/addons/snuggies`). Summary (`225` chars ≤ `250`-char limit) and categories verified below. |
| 8 | **Branding Assets (`branding/`)** | **PASS** | `branding/snuggies_curseforge_icon.png` (`400x400 px`, `160,807` bytes, square 1:1 avatar) and `branding/snuggies_curseforge_banner.png` (`1376x768 px`, `1,030,164` bytes, Gallery Image #1 hero banner) both exist and are ready. |
| 9 | **Gallery Screenshots (`SHOT-025` & `SHOT-026`)** | **READY (Non-Blocking)** | Gallery Image #1 (`snuggies_curseforge_banner.png`) is ready now. In-game captures `SHOT-025` (Campfire refresh toast in dual themes, `1920x1080`) and `SHOT-026` (Main Hub Horde/Alliance Leaderboards + Peak Camp Hours graph, `1920x1080`) remain **On Hold under Bugs-First Freeze** in Master Tracker V41 — non-blocking for `v1.0.0` upload; upload right after final live `v1.0.0` capture for maximum CurseForge conversion. |
| 10 | **Version Bump & Fresh Tag (`v1.0.0`)** | **READY** | Currently at `1.0.0-beta.8` in `Snuggies.toc:5`, `Snuggies.lua:33`, and `CHANGELOG.md`. Tag `v1.0.0` does **not** exist yet (latest tag is `v1.0.0-beta.8`). Ready to bump to `1.0.0`, sync to `WOWEngine`, and push fresh annotated tag `v1.0.0` immediately upon user greenlight. |
| 11 | **CurseForge `CF_API_KEY` & Live `beta.8` Smoke Test** | **NEEDS USER CONFIRMATION** | Confirm (1) GitHub Actions secret `CF_API_KEY` on `illusorybias/Snuggies` is active for CurseForge Project `1854001`, and (2) greenlight promoting `v1.0.0-beta.8` (`ERR-038`/`ERR-039`/`FU-061`/`FU-062`) → stable `v1.0.0`. *(Note: `FU-063` shared `SleepingBagQuest.lua` is cleanly scoped for post-launch `v1.1.0` and does not block `v1.0.0`.)* |

---

## 2. Exact 2-Item User Checklist (Under 2 Minutes to Go Live)

Reply once in **`Workspace Overlord (Cartman)`** with:

1. **CurseForge Project & Secret Check:** Confirm CurseForge Project `1854001` (`https://www.curseforge.com/wow/addons/snuggies`) and GitHub Actions secret `CF_API_KEY` on `illusorybias/Snuggies` are active (or confirm if you rotated the token).
2. **Stable `v1.0.0` Greenlight:** Confirm `v1.0.0-beta.8` live smoke test looks good and you want the squad to bump `Snuggies` to `1.0.0`, mirror byte-identical `Snuggies.lua` to `WOWEngine`, and push fresh tag `v1.0.0`.

---

## 3. Copy-Paste CurseForge Listing Metadata (Verified Limits)

- **Project URL:** `https://www.curseforge.com/wow/addons/snuggies` (`Project ID: 1854001`)
- **Short Summary** *(verified **225 characters** — safely under CurseForge's 250-char limit)*:
  ```text
  Campfire & Cozy Sleeping Bag invite manager, humorous refresh toasts, TOS-compliant native macros, and peer-synced Horde & Alliance Snuggies Leaderboards with visual stats graphs — built exclusively for WoW: Forever (1.60.1).
  ```
- **Primary Category:** `Chat & Communication`
- **Additional Categories:** `Buffs & Debuffs`, `Guild`, `Miscellaneous`
- **Avatar / Icon:** `branding/snuggies_curseforge_icon.png` (`400x400 px`)
- **Hero Banner / Gallery #1:** `branding/snuggies_curseforge_banner.png` (`1376x768 px`)
- **Full Project Description:** Copy from `LAUNCH_COPY.md` (includes `beta.4`–`beta.8` updates: 60-minute no-Bonus-XP refresh threshold, persistent `/s` toast with `(Sent #N)`, natural-language request classifier, and `/snuggies testphrase`).
- **Source / Issues / License:** `https://github.com/illusorybias/Snuggies` | `https://github.com/illusorybias/Snuggies/issues` | `MIT` (100% Free Forever)

---

## 4. Five-Minute CurseForge & `v1.0.0` Stable Launch Runbook

### Path A (Primary — Promote Existing Project `1854001` from `v1.0.0-beta.8` → Stable `v1.0.0`)

`Snuggies.toc` already has `## X-Curse-Project-ID: 1854001` wired in and `v1.0.0-beta.1`–`beta.8` already prove the pipeline. Once the 2-item checklist above is confirmed:

#### Step 1 — Bump `Snuggies.toc` & `Snuggies.lua` to `1.0.0` + Update `CHANGELOG.md` (Windows PowerShell)

```powershell
Set-Location C:\Users\gerdt\Github\Snuggies

# 1. Bump version to 1.0.0 in Snuggies.toc and Snuggies.lua
(Get-Content .\Snuggies.toc -Raw) -replace '(?m)^## Version:\s*.*$', '## Version: 1.0.0' |
  Set-Content .\Snuggies.toc -NoNewline -Encoding UTF8

(Get-Content .\Snuggies.lua -Raw) -replace 'S\.VERSION\s*=\s*"[^"]+"', 'S.VERSION = "1.0.0"' |
  Set-Content .\Snuggies.lua -NoNewline -Encoding UTF8

# 2. Prepend the v1.0.0 Stable header to CHANGELOG.md (preserving all beta history)
$v1Notes = @'
# Changelog

## 1.0.0 (Initial Stable Release — WoW: Forever 1.60.1 / Interface 16001)

- **First Stable Release (`v1.0.0`):** Promotes all verified `v1.0.0-beta.1` through `v1.0.0-beta.8` features and fixes to stable on CurseForge (`Project ID 1854001`) for World of Warcraft: Forever (`1.60.1` / `Interface 16001`).
- **Campfire & Cozy Sleeping Bag Suite:** 60-minute no-Bonus-XP refresh timer, persistent `SecureActionButtonTemplate` `/say` Ask & Host Invite toasts with `(Sent #N)` feedback and smart auto-hide (`FU-062`), bag-down Host Invite auto-toast (`ERR-038`), Group + In-Bag Leader/Suggest mode (`FU-059`), robust cuddle/bag/tent/buff natural-language request classifier + `/snuggies testphrase` (`FU-061`), and peer-synced Horde & Alliance Leaderboards with pure-Lua Peak Camp Hours graph.
- **Zero-Conflict WOWEngine Companion:** Byte-identical `Snuggies.lua` shared via `_G.SnuggiesLoaded` with live IllusoryBias Navy & Gold / Standard WoW dual theme switching.

'@
$oldChangelog = (Get-Content .\CHANGELOG.md -Raw) -replace '^# Changelog\r?\n\r?\n', ''
Set-Content .\CHANGELOG.md -Value ($v1Notes + $oldChangelog) -NoNewline -Encoding UTF8
```

#### Step 2 — Sync Byte-Identical `Snuggies.lua` to `WOWEngine` & Re-Verify Parity + Lua Validator

```powershell
# Copy Snuggies.lua to WOWEngine so both repos remain 100% byte-identical
Copy-Item -Path C:\Users\gerdt\Github\Snuggies\Snuggies.lua -Destination C:\Users\gerdt\Github\WOWEngine\Snuggies.lua -Force

# Verify identical SHA-256 hash
$hSnug = (Get-FileHash C:\Users\gerdt\Github\Snuggies\Snuggies.lua -Algorithm SHA256).Hash
$hWowe = (Get-FileHash C:\Users\gerdt\Github\WOWEngine\Snuggies.lua -Algorithm SHA256).Hash
Write-Host "Snuggies SHA-256 : $hSnug"
Write-Host "WOWEngine SHA-256: $hWowe"
if ($hSnug -ne $hWowe) { throw "SHA-256 parity mismatch! Stop before tagging." }

# Run Lua validator on BOTH repos (must exit 0 with 0 errors)
python C:\Users\gerdt\Github\WOWEngine\agent\lua_validator.py C:\Users\gerdt\Github\Snuggies
if ($LASTEXITCODE -ne 0) { throw "Snuggies lua_validator failed!" }
python C:\Users\gerdt\Github\WOWEngine\agent\lua_validator.py C:\Users\gerdt\Github\WOWEngine
if ($LASTEXITCODE -ne 0) { throw "WOWEngine lua_validator failed!" }
```

#### Step 3 — Commit, Create Fresh Annotated Tag `v1.0.0` (Single-Quoted Here-String), & Push

```powershell
Set-Location C:\Users\gerdt\Github\Snuggies

git status --short
git add Snuggies.toc Snuggies.lua CHANGELOG.md .pkgmeta README.md LAUNCH_READY.md LAUNCH_COPY.md
git commit -m "release: Snuggies v1.0.0 stable for WoW: Forever (1.60.1 / Interface 16001)"

$tagMsg = @'
Snuggies v1.0.0 (Stable — WoW: Forever 1.60.1 / Interface 16001)

- First stable release on CurseForge (Project ID 1854001)
- Persistent hardware-compliant SecureActionButtonTemplate /s Ask & Host toasts (FU-062)
- Robust natural-language cuddle/sleeping bag/tent/XP buff request classifier + /snuggies testphrase (FU-061)
- 60-minute no-Bonus-XP refresh timer, Unroll Bag / Item 211527 detection, Group Suggest mode (FU-059)
- Peer-synced Horde & Alliance Leaderboards, pure-Lua Peak Camp Hours graph, dual themes
- 100% Blizzard TOS-compliant & zero-conflict WOWEngine companion (_G.SnuggiesLoaded)
'@

git tag -a v1.0.0 -m $tagMsg
git push origin main
git push origin v1.0.0
```

#### Step 4 — Verify Automated Publish & Refresh CurseForge Page (~2 Minutes)

1. Watch **GitHub Actions** (`https://github.com/illusorybias/Snuggies/actions`) — confirm `Package & Publish Snuggies to CurseForge (WoW Forever)` completes green and uploads `Snuggies-v1.0.0.zip` marked as **Release** on CurseForge `1854001`.
2. On `https://authors.curseforge.com` → **Snuggies (`1854001`)**:
   - Confirm Project Summary (`225` chars), Categories (`Chat & Communication`, `Buffs & Debuffs`, `Guild`, `Miscellaneous`), Avatar (`snuggies_curseforge_icon.png`), and Gallery #1 (`snuggies_curseforge_banner.png`).
   - Paste refreshed `v1.0.0` description from `LAUNCH_COPY.md`.
   - *(Optional post-QA polish)* Upload `SHOT-025` & `SHOT-026` as Gallery #2 and #3 once captured.
3. **Sync Squad Trackers & Companion Release:**
   - Have **Mr. Mackey** close `FU-057` / `FU-061` / `FU-062` in Master Tracker V41 once live `v1.0.0` is verified.
   - Have **Kenny** cut `WOWEngine v1.60.21` (CurseForge `1834847`) with the synced `Snuggies.lua` `1.0.0` once `WOWEngine` `FU-058`/`ERR-040` beta QA passes.
   - Have **Wendy** fire the `LAUNCH_COPY.md` Discord / Reddit / X announcements once the `v1.0.0` Release file is live on CurseForge.

---

### Path B (Fallback — Confirm/Rotate `CF_API_KEY` or Re-Verify CurseForge Project Settings)

Use Path B **only** if GitHub Actions returns `401 Unauthorized` / `403 Forbidden` on CurseForge upload or if you want to verify/recreate CurseForge project settings:

1. **Generate / Rotate CurseForge API Token:**
   - Go to `https://authors.curseforge.com/account/api-tokens`, create a fresh token (e.g., `Snuggies-GitHub-Actions`), and copy it.
2. **Update GitHub Actions Secret:**
   - Open `https://github.com/illusorybias/Snuggies/settings/secrets/actions`.
   - Create or update repository secret **`CF_API_KEY`** with the token.
3. **Verify Project ID Match (Existing `1854001` vs. New Project):**
   - On `https://authors.curseforge.com`, open **Snuggies** → verify **Project ID** in the sidebar is `1854001` and Game Version includes **WoW: Forever (`1.60.1`)**.
   - If using a different Project ID, update `## X-Curse-Project-ID:` in `Snuggies.toc` **before** tagging (never overwrite an already-published tag; cut `v1.0.1` if `v1.0.0` was already pushed).
4. **Re-Run Failed Workflow (if token was rotated after pushing `v1.0.0`):**
   - Go to `https://github.com/illusorybias/Snuggies/actions`, open the failed `v1.0.0` run, and click **Re-run failed jobs** (no force-pushing tags needed).
