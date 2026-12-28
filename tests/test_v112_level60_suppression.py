#!/usr/bin/env python3
"""
Snuggies v1.1.2 Comprehensive Lupa Test Suite — Level 60 Prompt Suppression

Verifies:
  1. Levels 1-59 Outside Capital Cities (incl. Lv 1, 14, 42, 58->59 PLAYER_LEVEL_UP):
     - Campfire proximity toasts, Cozy Sleeping Bag Host/Ask prompts, 60m/45m/30m Raid Warnings
       + sound cues, <=15m expiring-buff toasts, 0->1->2->3 stack jokes, non-capital rested
       world inns (ERR-107), and 8-Capital-City auto-shutoff (FU-126) all work identically.
  2. Level 60 Full Prompt Suppression (incl. Pre-Existing v1.1.1 SavedVariables Upgrade):
     - Existing v1.1.1 SnuggiesDB table (with settings.suppressAtMaxLevel == nil and
       hostEnabled == true) migrates suppressAtMaxLevel = true automatically without reset.
     - Suppresses 100% of Snuggies automatic prompts: campfire/tent toast, sleeping bag cast/CD
       prompt, 60m/45m/30m Raid Warnings + PlaySound cues, <=15m refresh toast, 15s periodic
       ticker nags, stack 1/2/3 & 0-60s refresh banter chat reminders, /s /y /w auto-invites
       & redirect whispers, SUGGEST addon-comm popups, party join Thank-You toast, party leave
       Clear-Diamond toast, PvP mismatch chat reminders, capital-city-exit outdoor transition,
       and bundled passive SleepingBagTracker popups (Horde & Alliance parity).
  3. Live Classic PLAYER_LEVEL_UP (59 -> 60) Frame-Timing Quirk (Out-of-Combat & Mid-Combat):
     - Fires PLAYER_LEVEL_UP(60) while UnitLevel("player") STILL returns 59 on that frame.
     - Immediately caches playerMaxSeenLevel == 60, cancels active camp/nudge/expiry timers,
       hides & disarms visible SnuggiesToastFrame, SnuggiesToastSecureBtn, statusPill,
       miniBanner, and passive SleepingBagTracker window/arrow, and blocks all future prompts
       (0 protected C++ combat violations when hitting 60 mid-combat -> PLAYER_REGEN_ENABLED).
  4. Manual `/snuggies` Access & Settings Checkbox ("Disable All Prompts at Level 60 (Max Level)"):
     - `/snuggies` opens SnuggiesMainFrame cleanly at Level 60 with "OFF (Level 60 Max)" status,
       zero automatic buff nags, zero auto-first-open guide popup, and crisp Settings layout
       (0 2D widget overlap across all 19 checkboxes + macroBox), plus live opt-out/opt-in toggle.
"""
from __future__ import annotations

import sys
from pathlib import Path
from lupa import LuaRuntime

SNUGGIES_ROOT = Path(__file__).resolve().parent.parent


class AssertionCounter:
    def __init__(self) -> None:
        self.count = 0

    def check(self, cond: bool, msg: str = "Assertion failed") -> None:
        if not cond:
            raise AssertionError(msg)
        self.count += 1


def build_harness(preseed_v111_db: bool = False, init_level: int = 42, load_sleeping_bag_tracker: bool = True):
    lua = LuaRuntime(unpack_returned_tuples=True)

    setup_code = r"""
    _G.loadstring = _G.loadstring or load
    _G.unpack = _G.unpack or table.unpack
    _G.SnuggiesDB = nil
    _G.SlashCmdList = {}
    _G.UISpecialFrames = {}
    _G.BackdropTemplateMixin = {}
    _G.GENERAL = "General"
    _G.SOUNDKIT = { RAID_WARNING = 8959 }
    _G.ChatTypeInfo = { RAID_WARNING = { r = 1.0, g = 0.28, b = 0.0 } }

    local SECRET_SENTINEL = newproxy and newproxy(false) or { __secret = true }

    _G.__MS = {
        playerName = "Towelie",
        realmName = "Forever",
        faction = "Horde",
        playerLevel = 42,
        inCombat = false,
        inInstance = false,
        isResting = false,
        isDead = false,
        isAFK = false,
        isDND = false,
        inGroup = false,
        inRaid = false,
        isLeader = true,
        numGroupMembers = 0,
        raidTargetPlayer = 0,
        hasTarget = false,
        targetIsSelf = false,
        pvpDesired = false,
        bestMapID = 1411,
        realZoneText = "Durotar",
        zoneText = "Durotar",
        mapInfo = {
            [1411] = { mapID = 1411, name = "Durotar", parentMapID = 1414 },
            [1413] = { mapID = 1413, name = "The Barrens", parentMapID = 1414 },
            [1429] = { mapID = 1429, name = "Elwynn Forest", parentMapID = 1415 },
            [1434] = { mapID = 1434, name = "Stranglethorn Vale", parentMapID = 1415 },
            [1454] = { mapID = 1454, name = "Orgrimmar", parentMapID = 1414 },
            [1453] = { mapID = 1453, name = "Stormwind City", parentMapID = 1415 },
        },
        hasBagItem = true,
        bagCdStart = 0,
        bagCdDur = 0,
        nowTime = 1700000000,
        getTime = 5000.0,
        auras = {},
        chatSent = {},
        addonMsgs = {},
        invitesSent = {},
        raidWarnings = {},
        soundsPlayed = {},
        setRaidTargetCalls = 0,
        protectedViolations = 0,
        colonChecks = 0,
        eventFrames = {},
        stateDrivers = {},
        timers = {},
        tickers = {},
        secretSentinel = SECRET_SENTINEL,
    }
    local MS = _G.__MS

    local function checkSelf(self, expected, method)
        if not rawequal(self, expected) then
            error("ERR-108 P0 DOT-VS-COLON WIDGET CALL on :" .. tostring(method))
        end
        MS.colonChecks = MS.colonChecks + 1
    end

    local function guardProtected(w, opName)
        if w._isSecure and MS.inCombat then
            MS.protectedViolations = MS.protectedViolations + 1
            error("ADDON_ACTION_BLOCKED: protected secure widget mutated in combat via " .. tostring(opName))
        end
    end

    local function makeWidget(wType, name, parent, templates)
        local isSecure = (type(templates) == "string" and string.find(templates, "SecureActionButtonTemplate", 1, true) ~= nil)
        local w = {
            _type = wType,
            _name = name,
            _parent = parent,
            _templates = templates,
            _isSecure = isSecure,
            _shown = (wType ~= "Frame" and wType ~= "Button" and wType ~= "GameTooltip") and true or false,
            _enabled = true,
            _checked = false,
            _text = "",
            _strata = (parent and parent._strata) or "MEDIUM",
            _level = (parent and ((parent._level or 1) + 1)) or 1,
            _width = 120,
            _height = 24,
            _left = 200,
            _bottom = 300,
            _scale = 1.0,
            _toplevel = false,
            _attrs = {},
            _points = {},
            _scripts = {},
            _hooks = {},
            _events = {},
        }
        if name and name ~= "" then
            _G[name] = w
        end

        w.IsForbidden = function(self) checkSelf(self, w, "IsForbidden"); return false end
        w.IsProtected = function(self) checkSelf(self, w, "IsProtected"); return self._isSecure == true end
        w.IsShown = function(self) checkSelf(self, w, "IsShown"); return self._shown == true end
        w.IsVisible = function(self) checkSelf(self, w, "IsVisible"); return self._shown == true end
        w.Show = function(self)
            checkSelf(self, w, "Show")
            guardProtected(w, "Show")
            local was = self._shown
            self._shown = true
            if not was then
                if self._scripts.OnShow then self._scripts.OnShow(self) end
                if self._hooks.OnShow then for _, fn in ipairs(self._hooks.OnShow) do fn(self) end end
            end
        end
        w.Hide = function(self)
            checkSelf(self, w, "Hide")
            guardProtected(w, "Hide")
            local was = self._shown
            self._shown = false
            if was then
                if self._scripts.OnHide then self._scripts.OnHide(self) end
                if self._hooks.OnHide then for _, fn in ipairs(self._hooks.OnHide) do fn(self) end end
            end
        end
        w.SetShown = function(self, flag)
            checkSelf(self, w, "SetShown")
            if flag then self:Show() else self:Hide() end
        end
        w.Raise = function(self) checkSelf(self, w, "Raise") end
        w.Lower = function(self) checkSelf(self, w, "Lower") end
        w.SetToplevel = function(self, v) checkSelf(self, w, "SetToplevel"); guardProtected(w, "SetToplevel"); self._toplevel = v and true or false end
        w.SetFrameStrata = function(self, s) checkSelf(self, w, "SetFrameStrata"); guardProtected(w, "SetFrameStrata"); self._strata = s end
        w.GetFrameStrata = function(self) checkSelf(self, w, "GetFrameStrata"); return self._strata end
        w.SetFrameLevel = function(self, l) checkSelf(self, w, "SetFrameLevel"); guardProtected(w, "SetFrameLevel"); self._level = l end
        w.GetFrameLevel = function(self) checkSelf(self, w, "GetFrameLevel"); return self._level end
        w.SetSize = function(self, width, height) checkSelf(self, w, "SetSize"); guardProtected(w, "SetSize"); self._width = width; self._height = height end
        w.SetWidth = function(self, width) checkSelf(self, w, "SetWidth"); guardProtected(w, "SetWidth"); self._width = width end
        w.SetHeight = function(self, height) checkSelf(self, w, "SetHeight"); guardProtected(w, "SetHeight"); self._height = height end
        w.GetWidth = function(self) checkSelf(self, w, "GetWidth"); return self._width end
        w.GetHeight = function(self) checkSelf(self, w, "GetHeight"); return self._height end
        w.GetLeft = function(self) checkSelf(self, w, "GetLeft"); return self._left end
        w.GetBottom = function(self) checkSelf(self, w, "GetBottom"); return self._bottom end
        w.GetTop = function(self) checkSelf(self, w, "GetTop"); return self._bottom + self._height end
        w.GetRight = function(self) checkSelf(self, w, "GetRight"); return self._left + self._width end
        w.GetCenter = function(self) checkSelf(self, w, "GetCenter"); return self._left + (self._width / 2), self._bottom + (self._height / 2) end
        w.GetEffectiveScale = function(self) checkSelf(self, w, "GetEffectiveScale"); return self._scale end
        w.SetScale = function(self, s) checkSelf(self, w, "SetScale"); guardProtected(w, "SetScale"); self._scale = s end
        w.GetScale = function(self) checkSelf(self, w, "GetScale"); return self._scale end
        w.SetAlpha = function(self, a) checkSelf(self, w, "SetAlpha"); self._alpha = a end
        w.ClearAllPoints = function(self) checkSelf(self, w, "ClearAllPoints"); guardProtected(w, "ClearAllPoints"); self._points = {} end
        w.SetPoint = function(self, ...) checkSelf(self, w, "SetPoint"); guardProtected(w, "SetPoint"); table.insert(self._points, { ... }) end
        w.SetAllPoints = function(self, rel) checkSelf(self, w, "SetAllPoints"); guardProtected(w, "SetAllPoints"); self._points = { { "ALL", rel } } end
        w.GetPoint = function(self, idx) checkSelf(self, w, "GetPoint"); local p = self._points[idx or 1] or { "TOP", nil, "TOP", 0, -245 }; return unpack(p) end
        w.GetNumPoints = function(self) checkSelf(self, w, "GetNumPoints"); return #self._points end
        w.SetClampedToScreen = function(self) checkSelf(self, w, "SetClampedToScreen") end
        w.SetMovable = function(self) checkSelf(self, w, "SetMovable") end
        w.EnableMouse = function(self) checkSelf(self, w, "EnableMouse") end
        w.RegisterForDrag = function(self) checkSelf(self, w, "RegisterForDrag") end
        w.RegisterForClicks = function(self) checkSelf(self, w, "RegisterForClicks"); guardProtected(w, "RegisterForClicks") end
        w.StartMoving = function(self) checkSelf(self, w, "StartMoving") end
        w.StopMovingOrSizing = function(self) checkSelf(self, w, "StopMovingOrSizing") end
        w.SetBackdrop = function(self) checkSelf(self, w, "SetBackdrop") end
        w.SetBackdropColor = function(self) checkSelf(self, w, "SetBackdropColor") end
        w.SetBackdropBorderColor = function(self) checkSelf(self, w, "SetBackdropBorderColor") end
        w.SetHighlightTexture = function(self) checkSelf(self, w, "SetHighlightTexture") end
        w.SetPushedTexture = function(self) checkSelf(self, w, "SetPushedTexture") end
        w.SetNormalTexture = function(self) checkSelf(self, w, "SetNormalTexture") end
        w.LockHighlight = function(self) checkSelf(self, w, "LockHighlight") end
        w.UnlockHighlight = function(self) checkSelf(self, w, "UnlockHighlight") end
        w.SetTexture = function(self) checkSelf(self, w, "SetTexture") end
        w.SetColorTexture = function(self) checkSelf(self, w, "SetColorTexture") end
        w.SetTexCoord = function(self) checkSelf(self, w, "SetTexCoord") end
        w.SetRotation = function(self) checkSelf(self, w, "SetRotation") end
        w.SetVertexColor = function(self) checkSelf(self, w, "SetVertexColor") end
        w.SetJustifyH = function(self) checkSelf(self, w, "SetJustifyH") end
        w.SetJustifyV = function(self) checkSelf(self, w, "SetJustifyV") end
        w.SetWordWrap = function(self) checkSelf(self, w, "SetWordWrap") end
        w.SetNonSpaceWrap = function(self) checkSelf(self, w, "SetNonSpaceWrap") end
        w.SetSpacing = function(self) checkSelf(self, w, "SetSpacing") end
        w.SetFont = function(self) checkSelf(self, w, "SetFont") end
        w.GetFont = function(self) checkSelf(self, w, "GetFont"); return "Fonts\\FRIZQT__.TTF", 12, "" end
        w.SetTextColor = function(self) checkSelf(self, w, "SetTextColor") end
        w.SetText = function(self, t) checkSelf(self, w, "SetText"); self._text = tostring(t or "") end
        w.GetText = function(self) checkSelf(self, w, "GetText"); return self._text end
        w.GetStringWidth = function(self) checkSelf(self, w, "GetStringWidth"); return #(self._text or "") * 6 end
        w.GetStringHeight = function(self) checkSelf(self, w, "GetStringHeight"); return 14 end
        w.Enable = function(self) checkSelf(self, w, "Enable"); self._enabled = true end
        w.Disable = function(self) checkSelf(self, w, "Disable"); self._enabled = false end
        w.IsEnabled = function(self) checkSelf(self, w, "IsEnabled"); return self._enabled == true end
        w.SetEnabled = function(self, e) checkSelf(self, w, "SetEnabled"); self._enabled = e and true or false end
        w.SetChecked = function(self, c) checkSelf(self, w, "SetChecked"); self._checked = c and true or false end
        w.GetChecked = function(self) checkSelf(self, w, "GetChecked"); return self._checked == true end
        w.SetAttribute = function(self, k, v)
            checkSelf(self, w, "SetAttribute")
            guardProtected(w, "SetAttribute(" .. tostring(k) .. ")")
            self._attrs[k] = v
        end
        w.GetAttribute = function(self, k) checkSelf(self, w, "GetAttribute"); return self._attrs[k] end
        w.SetScript = function(self, ev, fn) checkSelf(self, w, "SetScript"); self._scripts[ev] = fn end
        w.GetScript = function(self, ev) checkSelf(self, w, "GetScript"); return self._scripts[ev] end
        w.HookScript = function(self, ev, fn)
            checkSelf(self, w, "HookScript")
            self._hooks[ev] = self._hooks[ev] or {}
            table.insert(self._hooks[ev], fn)
        end
        w.RegisterEvent = function(self, ev) checkSelf(self, w, "RegisterEvent"); self._events[ev] = true end
        w.RegisterUnitEvent = function(self, ev) checkSelf(self, w, "RegisterUnitEvent"); self._events[ev] = true end
        w.UnregisterEvent = function(self, ev) checkSelf(self, w, "UnregisterEvent"); self._events[ev] = nil end
        w.CreateTexture = function(self, tName)
            checkSelf(self, w, "CreateTexture")
            return makeWidget("Texture", tName, self, nil)
        end
        w.CreateFontString = function(self, fName)
            checkSelf(self, w, "CreateFontString")
            return makeWidget("FontString", fName, self, nil)
        end
        w.SetOwner = function(self) checkSelf(self, w, "SetOwner") end
        w.ClearLines = function(self) checkSelf(self, w, "ClearLines") end
        w.AddLine = function(self) checkSelf(self, w, "AddLine") end
        w.SetUnitBuff = function(self) checkSelf(self, w, "SetUnitBuff"); return true end

        if wType == "Frame" or wType == "Button" then
            table.insert(MS.eventFrames, w)
        end
        return w
    end

    _G.UIParent = makeWidget("Frame", "UIParent", nil, nil)
    _G.UIParent._shown = true
    _G.WorldFrame = makeWidget("Frame", "WorldFrame", nil, nil)
    _G.Minimap = makeWidget("Frame", "Minimap", _G.UIParent, nil)
    _G.Minimap._shown = true
    _G.GameTooltip = makeWidget("GameTooltip", "GameTooltip", _G.UIParent, nil)
    _G.RaidWarningFrame = makeWidget("Frame", "RaidWarningFrame", _G.UIParent, nil)

    _G.DEFAULT_CHAT_FRAME = {
        messages = {},
        AddMessage = function(self, msg)
            checkSelf(self, _G.DEFAULT_CHAT_FRAME, "AddMessage")
            table.insert(self.messages, tostring(msg))
        end,
    }

    _G.CreateFrame = function(wType, name, parent, templates)
        return makeWidget(wType, name, parent, templates)
    end
    _G.Mixin = function(dst, src)
        for k, v in pairs(src or {}) do dst[k] = v end
        return dst
    end
    _G.RegisterStateDriver = function(btn, state, expr)
        guardProtected(btn, "RegisterStateDriver")
        MS.stateDrivers[btn] = { state = state, expr = expr }
    end
    _G.UnregisterStateDriver = function(btn, state)
        guardProtected(btn, "UnregisterStateDriver")
        MS.stateDrivers[btn] = nil
    end

    _G.issecretvalue = function(v)
        return rawequal(v, SECRET_SENTINEL)
    end
    _G.time = function() return MS.nowTime end
    _G.GetTime = function() return MS.getTime end
    _G.date = function(fmt)
        if fmt == "%Y-%m-%d" then return "2026-12-28" end
        if fmt == "%H" then return "14" end
        return "2026-12-28"
    end
    _G.strsplit = function(sep, s)
        local out = {}
        for part in string.gmatch(s, "([^|]+)") do
            table.insert(out, part)
        end
        return unpack(out)
    end

    _G.InCombatLockdown = function() return MS.inCombat == true end
    _G.IsInInstance = function() return MS.inInstance == true end
    _G.IsResting = function() return MS.isResting == true end
    _G.UnitIsDeadOrGhost = function() return MS.isDead == true end
    _G.UnitIsAFK = function() return MS.isAFK == true end
    _G.UnitIsDND = function() return MS.isDND == true end
    _G.UnitName = function(u)
        if u == "player" then return MS.playerName end
        return "Camper"
    end
    _G.GetRealmName = function() return MS.realmName end
    _G.UnitFactionGroup = function() return MS.faction end
    _G.UnitLevel = function() return MS.playerLevel end
    _G.UnitExists = function(u)
        if u == "target" then return MS.hasTarget == true end
        return u == "player"
    end
    _G.UnitIsUnit = function(a, b)
        if a == "target" and b == "player" then return MS.targetIsSelf == true end
        return a == b
    end
    _G.UnitInParty = function() return false end
    _G.UnitIsPVP = function() return MS.pvpDesired == true end
    _G.GetPVPDesired = function() return MS.pvpDesired == true end
    _G.IsInGroup = function() return MS.inGroup == true end
    _G.IsInRaid = function() return MS.inRaid == true end
    _G.IsInGuild = function() return true end
    _G.UnitIsGroupLeader = function() return MS.isLeader == true end
    _G.UnitIsGroupAssistant = function() return false end
    _G.GetNumGroupMembers = function() return MS.numGroupMembers end
    _G.GetRaidTargetIndex = function(u)
        if u == "player" then return MS.raidTargetPlayer end
        return 0
    end
    _G.SetRaidTarget = function()
        MS.setRaidTargetCalls = MS.setRaidTargetCalls + 1
        error("ERR-065 REGRESSION: direct SetRaidTarget() is protected on Interface 16001!")
    end

    _G.GetRealZoneText = function() return MS.realZoneText end
    _G.GetZoneText = function() return MS.zoneText end
    _G.C_Map = {
        GetBestMapForUnit = function(unit)
            if unit ~= "player" then return nil end
            return MS.bestMapID
        end,
        GetMapInfo = function(mapID)
            return MS.mapInfo[mapID]
        end,
        GetPlayerMapPosition = function() return nil end,
    }

    _G.C_Item = {
        GetItemCount = function(item)
            if item == 211527 or item == "Cozy Sleeping Bag" then
                return MS.hasBagItem and 1 or 0
            end
            return 0
        end,
        GetItemSpell = function(itemID)
            if itemID == 211527 then return "Unroll Bag", 429961 end
            return nil, nil
        end,
    }
    _G.C_Container = {
        GetItemCooldown = function(itemID)
            if itemID == 211527 then
                return MS.bagCdStart, MS.bagCdDur, 1
            end
            return 0, 0, 1
        end,
        GetContainerNumSlots = function() return 0 end,
    }
    _G.C_QuestLog = {
        IsQuestFlaggedCompleted = function() return false end,
        GetNumQuestLogEntries = function() return 0 end,
    }
    _G.C_Spell = {
        GetSpellName = function(spellID)
            if spellID == 429961 then return "Unroll Bag" end
            return ""
        end,
    }
    _G.C_UnitAuras = {
        GetAuraDataByIndex = function(unit, idx, filter)
            if unit ~= "player" then return nil end
            return MS.auras[idx]
        end,
    }
    _G.C_PartyInfo = {
        InviteUnit = function(name)
            table.insert(MS.invitesSent, tostring(name))
        end,
        LeaveParty = function()
            MS.inGroup = false
            MS.numGroupMembers = 0
        end,
    }
    _G.C_ChatInfo = {
        RegisterAddonMessagePrefix = function() return true end,
        SendAddonMessage = function(prefix, payload, channel, target)
            table.insert(MS.addonMsgs, { prefix = prefix, payload = payload, channel = channel, target = target })
        end,
    }
    _G.SendChatMessage = function(msg, chatType, _, target)
        table.insert(MS.chatSent, { msg = tostring(msg), chatType = tostring(chatType), target = target })
    end
    _G.GetChannelList = function()
        return 1, "General - " .. tostring(MS.realZoneText or "Zone"), false
    end
    _G.GetChannelName = function(ch)
        if ch == 1 or ch == "General" then return 1, "General" end
        return 0, nil
    end
    _G.RaidNotice_AddMessage = function(_, msg)
        table.insert(MS.raidWarnings, tostring(msg))
    end
    _G.PlaySound = function(soundID, channel)
        table.insert(MS.soundsPlayed, { id = soundID, channel = channel })
    end
    _G.GetCVarBool = function(name)
        if name == "ActionButtonUseKeyDown" then return false end
        return false
    end

    _G.C_Timer = {
        After = function(delay, fn)
            if delay == 0 then
                fn()
            else
                table.insert(MS.timers, { delay = delay, fn = fn, cancelled = false })
            end
        end,
        NewTimer = function(delay, fn)
            local t = { delay = delay, fn = fn, cancelled = false }
            t.Cancel = function(self) self.cancelled = true end
            table.insert(MS.timers, t)
            return t
        end,
        NewTicker = function(interval, fn)
            local t = { delay = interval, fn = fn, cancelled = false, ticker = true }
            t.Cancel = function(self) self.cancelled = true end
            table.insert(MS.tickers, t)
            return t
        end,
    }

    _G.__fireEvent = function(event, ...)
        for _, f in ipairs(MS.eventFrames) do
            if f._events[event] and f._scripts.OnEvent then
                f._scripts.OnEvent(f, event, ...)
            end
        end
    end

    _G.__flushTimers = function()
        local snapshot = {}
        for i = 1, #MS.timers do
            snapshot[i] = MS.timers[i]
        end
        MS.timers = {}
        for i = 1, #snapshot do
            local t = snapshot[i]
            if not t.cancelled then
                t.fn()
            end
        end
    end

    _G.__fireTickers = function()
        for i = 1, #MS.tickers do
            local tk = MS.tickers[i]
            if not tk.cancelled then
                tk.fn()
            end
        end
    end
    """
    lua.execute(setup_code)
    lua.globals().__MS.playerLevel = init_level

    if preseed_v111_db:
        # Simulate an existing v1.1.1 player's SavedVariables loaded BEFORE PLAYER_LOGIN
        # (suppressAtMaxLevel is nil, hostEnabled was left true from leveling!)
        lua.execute("""
        _G.SnuggiesDB = {
            settings = {
                hostEnabled = true,
                autoToggleHostByBag = true,
                autoArmOnBagCast = true,
                autoInviteAllRequests = true,
                useHumorousAskLines = true,
                thankYouToast = true,
                useCheekyThankLines = true,
                smartBuffAskOnThanks = true,
                cheekyLeaveMessage = true,
                restedStackJokes = true,
                autoLeaveWhenRested = true,
                raidWarningAlerts = true,
                redirectDerivatives = true,
                refreshToasts = true,
                hostSayButtonToast = true,
                turnoverToast = true,
                pvpMismatchWarning = true,
                hostDiamondMarker = true,
                settingsRev = 2,
                refreshWarnMins = 60,
                -- NOTE: suppressAtMaxLevel intentionally omitted (nil) to verify v1.1.1 -> v1.1.2 migration!
            },
            guideSeen = false,
            hideAutoGuide = false,
        }
        """)

    files = ["IllusoryBiasHub.lua", "SnuggiesJokes.lua", "Snuggies.lua"]
    if load_sleeping_bag_tracker:
        files.append("SleepingBagTracker.lua")

    loader = lua.eval(
        "function(src, chunkName) local fn, err = loadstring(src, chunkName); "
        "if not fn then error(err) end; return fn('Snuggies', {}) end"
    )
    for fname in files:
        fpath = SNUGGIES_ROOT / fname
        code = fpath.read_text(encoding="utf-8")
        loader(code, "@" + fname)

    return lua


def test_levels_1_to_59_normal_prompts(ac: AssertionCounter) -> int:
    """1. Verify Levels 1-59 outside Capital Cities prompt normally (and preserve FU-126 & ERR-107)."""
    colon_total = 0
    for test_lv, fac, map_id, zone in (
        (1,  "Horde",    1411, "Durotar"),
        (14, "Alliance", 1429, "Elwynn Forest"),
        (42, "Horde",    1413, "The Barrens"),
        (58, "Alliance", 1434, "Stranglethorn Vale"),
    ):
        lua = build_harness(preseed_v111_db=False, init_level=test_lv)
        S = lua.globals().Snuggies
        MS = lua.globals().__MS
        fire = lua.globals().__fireEvent
        flush = lua.globals().__flushTimers

        MS.faction = fac
        MS.bestMapID = map_id
        MS.realZoneText = zone
        MS.zoneText = zone
        MS.hasBagItem = (test_lv >= 14)
        MS.bagCdStart = 0
        MS.bagCdDur = 0

        ac.check(S.VERSION == "1.1.2", f"Expected S.VERSION == '1.1.2', got {S.VERSION}")
        fire("PLAYER_LOGIN")
        fire("PLAYER_ENTERING_WORLD")
        flush()

        ac.check(S.GetPlayerLevel(S) == test_lv, f"Expected player level {test_lv}, got {S.GetPlayerLevel(S)}")
        ac.check(S.IsPlayerAtMaxLevel(S) is False, f"Level {test_lv} must NOT be max level")
        ac.check(S.IsMaxLevelSuppressed(S) is False, f"Level {test_lv} must NOT be max-level suppressed")

        # Campfire proximity prompt works at Lv 1..59
        MS.auras = lua.table_from([
            {"name": "Cozy Fire", "applications": 1, "expirationTime": MS.getTime + 300, "spellId": 7353},
        ], recursive=True)
        S.bagDownUntil = 0
        S.lastToastAt = 0
        S.snoozeUntil = 0
        S.EvaluatePlayerBuffs(S)
        ac.check(S.toastFrame is not None and S.toastFrame.IsShown(S.toastFrame) is True,
                 f"Level {test_lv} in {zone} must show Cozy Fire refresh/host toast!")
        S.toastFrame.Hide(S.toastFrame)

        # Expiring 3/3 buff Raid Warning + PlaySound at 45m works at Lv 1..59
        rw_before = len(MS.raidWarnings)
        snd_before = len(MS.soundsPlayed)
        MS.auras = lua.table_from([
            {"name": "Well-Rested", "applications": 3, "expirationTime": MS.getTime + (44 * 60), "spellId": 429959},
        ], recursive=True)
        S.EvaluatePlayerBuffs(S)
        ac.check(len(MS.raidWarnings) == rw_before + 1, f"Level {test_lv} must fire 45m Raid Warning")
        ac.check(len(MS.soundsPlayed) == snd_before + 1, f"Level {test_lv} must play Raid Warning sound cue")

        # If Lv 58, fire PLAYER_LEVEL_UP(59) while UnitLevel still returns 58 -> still prompts normally at Lv 59!
        if test_lv == 58:
            fire("PLAYER_LEVEL_UP", 59)
            ac.check(S.playerMaxSeenLevel == 59, f"Expected playerMaxSeenLevel == 59, got {S.playerMaxSeenLevel}")
            ac.check(S.IsPlayerAtMaxLevel(S) is False, "Level 59 must NOT be max level")
            ac.check(S.IsMaxLevelSuppressed(S) is False, "Level 59 must NOT suppress prompts")
            MS.auras = lua.table_from([
                {"name": "Cozy Fire", "applications": 1, "expirationTime": MS.getTime + 300, "spellId": 7353},
            ], recursive=True)
            S.lastToastAt = 0
            S.snoozeUntil = 0
            S.EvaluatePlayerBuffs(S)
            ac.check(S.toastFrame.IsShown(S.toastFrame) is True, "Level 59 must still show Cozy Fire prompt!")
            S.toastFrame.Hide(S.toastFrame)

            # Verify ERR-107 rested world inn (Booty Bay) stays ON at Lv 59
            MS.realZoneText = "Booty Bay"
            MS.zoneText = "Booty Bay"
            MS.isResting = True
            fire("PLAYER_UPDATE_RESTING")
            S.lastToastAt = 0
            S.EvaluatePlayerBuffs(S)
            ac.check(S.toastFrame.IsShown(S.toastFrame) is True, "Level 59 rested Booty Bay inn must stay ON (ERR-107)")

            # Verify FU-126 Capital City (Stormwind City) still turns OFF at Lv 59
            MS.bestMapID = 1453
            MS.realZoneText = "Stormwind City"
            MS.zoneText = "Stormwind City"
            fire("ZONE_CHANGED_NEW_AREA")
            ac.check(S.toastFrame.IsShown(S.toastFrame) is False, "Level 59 entering Stormwind City must hide toast (FU-126)")

        colon_total += MS.colonChecks
    return colon_total


def test_level60_full_suppression_and_v111_migration(ac: AssertionCounter) -> int:
    """2. Verify Level 60 suppresses 100% of Snuggies prompts (incl. v1.1.1 SavedVariables migration & H/A parity)."""
    colon_total = 0
    for fac, out_map, out_zone, city_map, city_zone, owns_bag in (
        ("Horde",    1411, "Durotar",       1454, "Orgrimmar",      True),
        ("Alliance", 1429, "Elwynn Forest", 1453, "Stormwind City", False),
    ):
        lua = build_harness(preseed_v111_db=True, init_level=60, load_sleeping_bag_tracker=True)
        S = lua.globals().Snuggies
        MS = lua.globals().__MS
        fire = lua.globals().__fireEvent
        flush = lua.globals().__flushTimers
        fire_tickers = lua.globals().__fireTickers

        MS.faction = fac
        MS.bestMapID = out_map
        MS.realZoneText = out_zone
        MS.zoneText = out_zone
        MS.hasBagItem = owns_bag
        MS.pvpDesired = True          # would normally trigger PvP mismatch chat warning!
        MS.raidTargetPlayer = 3       # wearing Purple Diamond tank/healer raid mark at 60!

        fire("PLAYER_LOGIN")
        fire("PLAYER_ENTERING_WORLD")
        flush()

        # 2a. Verify seamless v1.1.1 -> v1.1.2 SavedVariables migration (suppressAtMaxLevel defaults to true when nil)
        db = S.EnsureDB(S)
        ac.check(db.settings.suppressAtMaxLevel is True,
                 "Pre-existing v1.1.1 SavedVariables with nil suppressAtMaxLevel MUST default to True!")
        ac.check(S.IsPlayerAtMaxLevel(S) is True, "Level 60 must be detected as max level")
        ac.check(S.IsMaxLevelSuppressed(S) is True, "Level 60 must be suppressed by default")
        ac.check(S.IsHostActive(S) is False, "IsHostActive must be False at Level 60 even when v1.1.1 hostEnabled was True")
        paused, reason = S.IsAutoPaused(S)
        ac.check(paused is True and "Level 60" in str(reason), f"IsAutoPaused must report Level 60, got {paused}/{reason}")

        # Zero login chat spam ("Auto-Mode: HOSTING ON"), zero sounds, zero Raid Warnings, zero passive SleepingBagTracker popups!
        ac.check(len(lua.globals().DEFAULT_CHAT_FRAME.messages) == 0,
                 f"Level 60 login must print 0 automatic chat messages, got: {list(lua.globals().DEFAULT_CHAT_FRAME.messages.values())}")
        ac.check(len(MS.raidWarnings) == 0, "Level 60 login must fire 0 Raid Warnings")
        ac.check(len(MS.soundsPlayed) == 0, "Level 60 login must play 0 sounds")
        ac.check(len(MS.addonMsgs) == 0, "Level 60 login must send 0 automatic 5s BroadcastSelfStats packets")

        sb_mod = lua.globals().WOWEngineModules["SleepingBagTracker"]
        sb_api = sb_mod.api
        ac.check(sb_api.sleepingBagFrame is None or sb_api.sleepingBagFrame.IsShown(sb_api.sleepingBagFrame) is False,
                 "Bundled SleepingBagTracker must NOT passively pop up at Level 60 even when bag is unowned!")
        ac.check(sb_api.sleepingBagArrowFrame is None or sb_api.sleepingBagArrowFrame.IsShown(sb_api.sleepingBagArrowFrame) is False,
                 "Bundled SleepingBagTracker arrow must NOT passively pop up at Level 60!")

        # 2b. Hammer EVERY automatic prompt vector at Level 60:
        #   - Campfire + Tent proximity
        #   - Expiring 3/3 Well-Rested at 45m (RaidWarning) & 10m (clickable toast) & 15s ticker
        #   - Stack transitions 0 -> 1 -> 2 -> 3 & 0-60s refresh camp
        #   - Cozy Sleeping Bag cast & BAG_UPDATE_COOLDOWN
        #   - /s, /y, /w chat requests & ADDON SUGGEST/PING
        #   - Joining & leaving a 5-man group while marked {rt3} and PvP-flagged
        #   - Walking into and OUT OF Orgrimmar / Stormwind City back into Durotar / Elwynn Forest
        MS.auras = lua.table_from([
            {"name": "Cozy Fire", "applications": 1, "expirationTime": MS.getTime + 300, "spellId": 7353},
        ], recursive=True)
        fire("UNIT_AURA", "player")
        flush()
        S.EvaluatePlayerBuffs(S)
        fire_tickers()

        for rem_mins in (55, 44, 29, 12, 3):
            MS.auras = lua.table_from([
                {"name": "Cozy Fire", "applications": 1, "expirationTime": MS.getTime + 300, "spellId": 7353},
                {"name": "Well-Rested", "applications": 3, "expirationTime": MS.getTime + (rem_mins * 60), "spellId": 429959},
            ], recursive=True)
            S.lastToastAt = 0
            S.snoozeUntil = 0
            fire("UNIT_AURA", "player")
            flush()
            S.EvaluatePlayerBuffs(S)
            fire_tickers()

        for stack_n in (1, 2, 3):
            MS.getTime = MS.getTime + 65.0
            MS.auras = lua.table_from([
                {"name": "Cozy Fire", "applications": 1, "expirationTime": MS.getTime + 300, "spellId": 7353},
                {"name": "Well-Rested", "applications": stack_n, "expirationTime": MS.getTime + 7200, "spellId": 429959},
            ], recursive=True)
            fire("UNIT_AURA", "player")
            flush()
            S.EvaluatePlayerBuffs(S)

        fire("UNIT_SPELLCAST_SUCCEEDED", "player", "cast-lv60", 429961)
        MS.bagCdStart = MS.getTime
        MS.bagCdDur = 7200
        MS.getTime = MS.getTime + 1.0
        fire("BAG_UPDATE_COOLDOWN")

        fire("CHAT_MSG_SAY", "can i get a snuggies invite pls?", "LowbieA-Forever")
        fire("CHAT_MSG_YELL", "LF sleeping bag buff!", "LowbieB-Forever")
        fire("CHAT_MSG_WHISPER", "snuggies inv", "LowbieC-Forever")
        fire("CHAT_MSG_ADDON", "SNUGGIES", "SUGGEST|LowbieD-Forever|LowbieD", "PARTY", "PartyMate-Forever")
        fire("CHAT_MSG_ADDON", "SNUGGIES", "PING", "GUILD", "GuildMate-Forever")

        # Join party near campfire -> leave party while marked {rt3}
        MS.inGroup = True
        MS.numGroupMembers = 3
        MS.isLeader = True
        fire("GROUP_ROSTER_UPDATE")
        fire("UNIT_FACTION", "player")
        flush()
        MS.inGroup = False
        MS.numGroupMembers = 0
        fire("GROUP_ROSTER_UPDATE")
        flush()

        # Enter Capital City and walk BACK OUT into outdoor zone near a campfire at Level 60
        MS.bestMapID = city_map
        MS.realZoneText = city_zone
        MS.zoneText = city_zone
        fire("ZONE_CHANGED_NEW_AREA")
        MS.bestMapID = out_map
        MS.realZoneText = out_zone
        MS.zoneText = out_zone
        fire("ZONE_CHANGED_NEW_AREA")
        fire("QUEST_LOG_UPDATE")
        flush()

        # Direct automatic calls to every toast/alert producer must ALSO stay 100% suppressed at Level 60
        S.ShowRefreshToast(S, False, 300, None)
        S.ShowHostInviteToast(S, True)
        S.ShowThankYouToast(S, False)
        S.ShowLeavePartyToast(S, True, False)
        S.ShowFarewellToast(S, False, False)
        S.ShowRestedStackJokeToast(S, 1, False)
        S.ShowRestedStackJokeToast(S, 3, False)
        S.ShowPointsBanterToast(S, "Banter test", "Title", 1)
        S.ShowClearDiamondToast(S, "Done")
        S.ShowRaidWarning(S, "Should never fire at 60", True)
        S.SendAutoPartyOrLocalJoke(S, "Should never fire at 60", "Stack 3/3")

        ac.check(S.toastFrame is None or S.toastFrame.IsShown(S.toastFrame) is False,
                 f"0 toasts may ever appear automatically at Level 60 ({fac})!")
        ac.check(S.toastSecureBtn is None or S.toastSecureBtn.IsShown(S.toastSecureBtn) is False,
                 f"toastSecureBtn must never be shown at Level 60 ({fac})!")
        ac.check(len(MS.invitesSent) == 0, f"0 auto-invites at Level 60 ({fac}), got {len(MS.invitesSent)}")
        ac.check(len(MS.chatSent) == 0, f"0 automated chat/whisper messages at Level 60 ({fac}), got {len(MS.chatSent)}")
        ac.check(len(MS.raidWarnings) == 0, f"0 Raid Warnings at Level 60 ({fac}), got {len(MS.raidWarnings)}")
        ac.check(len(MS.soundsPlayed) == 0, f"0 sound cues at Level 60 ({fac}), got {len(MS.soundsPlayed)}")
        ac.check(len(lua.globals().DEFAULT_CHAT_FRAME.messages) == 0,
                 f"0 automatic local chat reminders at Level 60 ({fac}), got {list(lua.globals().DEFAULT_CHAT_FRAME.messages.values())}")
        ac.check(MS.setRaidTargetCalls == 0, "ERR-065: 0 direct SetRaidTarget calls")

        colon_total += MS.colonChecks
    return colon_total


def test_live_player_level_up_59_to_60_quirk(ac: AssertionCounter) -> int:
    """3. Verify live PLAYER_LEVEL_UP 59->60 (while UnitLevel('player') still returns 59!) both out-of-combat & in-combat."""
    colon_total = 0
    for ding_in_combat in (False, True):
        lua = build_harness(preseed_v111_db=False, init_level=59, load_sleeping_bag_tracker=True)
        S = lua.globals().Snuggies
        MS = lua.globals().__MS
        fire = lua.globals().__fireEvent
        flush = lua.globals().__flushTimers

        MS.hasBagItem = False  # so SleepingBagTracker is also eligible & shown at Lv 59!
        fire("PLAYER_LOGIN")
        fire("PLAYER_ENTERING_WORLD")
        flush()

        sb_api = lua.globals().WOWEngineModules["SleepingBagTracker"].api
        ac.check(sb_api.sleepingBagFrame is not None and sb_api.sleepingBagFrame.IsShown(sb_api.sleepingBagFrame) is True,
                 "At Level 59 without bag, SleepingBagTracker frame is initially visible")

        # Give player bag + active hosting + visible toast + statusPill + miniBanner + pending timers at Level 59
        MS.hasBagItem = True
        S.statusPill = lua.globals().CreateFrame("Frame", None, lua.globals().UIParent)
        S.statusPill.Show(S.statusPill)
        S.miniBanner = lua.globals().CreateFrame("Frame", None, lua.globals().UIParent)
        S.miniBanner.Show(S.miniBanner)
        S.ArmBagDown(S, 5)
        S.ShowHostInviteToast(S, True)
        S.StartRefreshCampCadence(S, 5000)

        ac.check(S.toastFrame.IsShown(S.toastFrame) is True, "At Level 59, SnuggiesToastFrame is visible before ding")
        ac.check(S.toastSecureBtn.IsShown(S.toastSecureBtn) is True, "At Level 59, SnuggiesToastSecureBtn is visible before ding")
        ac.check(S.statusPill.IsShown(S.statusPill) is True, "statusPill visible before ding")
        ac.check(S.miniBanner.IsShown(S.miniBanner) is True, "miniBanner visible before ding")

        if ding_in_combat:
            # Enter combat (killing the final mob to ding Level 60!)
            MS.inCombat = True
            fire("PLAYER_REGEN_DISABLED")
            S._pendingPostCombatSayMode = "ask"
            S._pendingClearDiamond = True

        # CRITICAL CLASSIC QUIRK: Fire PLAYER_LEVEL_UP with arg1 = 60 while MS.playerLevel (UnitLevel("player")) STILL returns 59!
        ac.check(MS.playerLevel == 59, "UnitLevel('player') must still be 59 during PLAYER_LEVEL_UP callback")
        rw_before = len(MS.raidWarnings)
        snd_before = len(MS.soundsPlayed)
        chat_before = len(MS.chatSent)

        fire("PLAYER_LEVEL_UP", 60)

        ac.check(MS.protectedViolations == 0, f"0 protected C++ combat violations on 59->60 ding (in_combat={ding_in_combat})")
        ac.check(S.playerMaxSeenLevel == 60, f"playerMaxSeenLevel must cache 60 even while UnitLevel==59, got {S.playerMaxSeenLevel}")
        ac.check(S.GetPlayerLevel(S) == 60, "GetPlayerLevel() must return 60 immediately")
        ac.check(S.IsPlayerAtMaxLevel(S) is True, "IsPlayerAtMaxLevel() must be True immediately on ding frame")
        ac.check(S.IsMaxLevelSuppressed(S) is True, "IsMaxLevelSuppressed() must be True immediately on ding frame")

        # Every visible Snuggies toast, pill, banner & passive SleepingBagTracker window MUST hide immediately!
        ac.check(S.toastFrame.IsShown(S.toastFrame) is False, "SnuggiesToastFrame must immediately hide on 59->60 ding!")
        ac.check(S.statusPill.IsShown(S.statusPill) is False, "statusPill must immediately hide on 59->60 ding!")
        ac.check(S.miniBanner.IsShown(S.miniBanner) is False, "miniBanner must immediately hide on 59->60 ding!")
        ac.check(sb_api.sleepingBagFrame.IsShown(sb_api.sleepingBagFrame) is False,
                 "Passive SleepingBagTracker window must immediately hide on 59->60 ding!")
        ac.check(S.bagDownUntil == 0, "bagDownUntil must clear on 59->60 ding")
        ac.check(S._pendingPostCombatSayMode is None, "_pendingPostCombatSayMode must clear on 59->60 ding")
        ac.check(S._pendingClearDiamond is False, "_pendingClearDiamond must clear on 59->60 ding")

        if ding_in_combat:
            # Drop combat after mob kill -> verify clean secure overlay disarm & 0 deferred post-combat popups!
            MS.inCombat = False
            fire("PLAYER_REGEN_ENABLED")

        flush()
        ac.check(MS.protectedViolations == 0, "0 protected C++ violations after PLAYER_REGEN_ENABLED")
        ac.check(S.toastFrame.IsShown(S.toastFrame) is False, "toastFrame stays hidden after timers/combat flush")
        ac.check(S.toastSecureBtn.IsShown(S.toastSecureBtn) is False, "toastSecureBtn disarmed & hidden after 59->60 ding")
        ac.check(S.toastSecureBtn.GetAttribute(S.toastSecureBtn, "macrotext") == "", "toastSecureBtn macrotext cleared")
        ac.check(MS.stateDrivers[S.toastSecureBtn] is None, "toastSecureBtn state driver unregistered")

        # Keep MS.playerLevel == 59 and fire Cozy Fire + chat requests -> playerMaxSeenLevel == 60 still blocks 100%!
        MS.auras = lua.table_from([
            {"name": "Cozy Fire", "applications": 1, "expirationTime": MS.getTime + 300, "spellId": 7353},
        ], recursive=True)
        S.lastToastAt = 0
        S.snoozeUntil = 0
        fire("UNIT_AURA", "player")
        S.EvaluatePlayerBuffs(S)
        fire("CHAT_MSG_SAY", "snuggies inv pls!", "CamperAfterDing-Forever")
        flush()

        ac.check(S.toastFrame.IsShown(S.toastFrame) is False, "Future prompts remain blocked even while UnitLevel lags at 59")
        ac.check(len(MS.raidWarnings) == rw_before, "0 Raid Warnings after 59->60 ding")
        ac.check(len(MS.soundsPlayed) == snd_before, "0 sounds after 59->60 ding")
        ac.check(len(MS.chatSent) == chat_before, "0 automated chats after 59->60 ding")

        colon_total += MS.colonChecks
    return colon_total


def test_manual_snuggies_ui_and_settings_checkbox(ac: AssertionCounter) -> int:
    """4. Verify manual `/snuggies` opens cleanly at Level 60 with Settings checkbox & 0 widget overlaps."""
    lua = build_harness(preseed_v111_db=True, init_level=60, load_sleeping_bag_tracker=True)
    S = lua.globals().Snuggies
    MS = lua.globals().__MS
    fire = lua.globals().__fireEvent
    slash = lua.eval("function(msg) SlashCmdList['SNUGGIES'](msg) end")

    MS.hasBagItem = False  # Ensure "Get Sleeping Bag!" CTA & first-open guide are ALSO suppressed on manual /snuggies at 60!
    MS.auras = lua.table_from([
        {"name": "Cozy Fire", "applications": 1, "expirationTime": MS.getTime + 300, "spellId": 7353},
    ], recursive=True)

    fire("PLAYER_LOGIN")
    fire("PLAYER_ENTERING_WORLD")

    # Manual `/snuggies` opens Main Hub cleanly with ZERO automatic buff nags, ZERO toasts, ZERO auto-guide popup!
    slash("")
    ac.check(S.mainFrame is not None and S.mainFrame.IsShown(S.mainFrame) is True,
             "Manual `/snuggies` must open SnuggiesMainFrame cleanly at Level 60!")
    ac.check(S.toastFrame is None or S.toastFrame.IsShown(S.toastFrame) is False,
             "Opening `/snuggies` at Level 60 must NOT trigger any automatic buff toast!")
    ac.check(S.guideFrame is None or S.guideFrame.IsShown(S.guideFrame) is False,
             "Opening `/snuggies` at Level 60 must NOT auto-pop the first-open tutorial popup!")
    ac.check(S.mainFrame.questTrackerBtn.IsShown(S.mainFrame.questTrackerBtn) is False,
             "Get Sleeping Bag! CTA button in Hub header must stay hidden at Level 60!")
    ac.check(len(MS.raidWarnings) == 0 and len(MS.soundsPlayed) == 0,
             "Opening `/snuggies` at Level 60 must trigger 0 Raid Warnings and 0 sounds!")

    status_txt = S.mainFrame.statusText.GetText(S.mainFrame.statusText)
    ac.check("OFF (Level 60 Max)" in status_txt,
             f"Main Hub status strip at Level 60 must display 'OFF (Level 60 Max)', got: {status_txt}")
    ac.check("PvP: Check" not in status_txt, "Main Hub status strip must not nag about PvP at Level 60")

    # Switch to Settings tab & verify "Disable All Prompts at Level 60 (Max Level)" checkbox exists and is checked ON
    S.activeTab = "Settings"
    S.RefreshMainUI(S)
    cb_lv60 = S.mainFrame.setPanel.checks["suppressAtMaxLevel"]
    ac.check(cb_lv60 is not None, "Settings tab must expose suppressAtMaxLevel checkbox")
    ac.check(cb_lv60.GetChecked(cb_lv60) is True, "suppressAtMaxLevel checkbox must be checked ON by default")
    cb_label = cb_lv60.text.GetText(cb_lv60.text)
    ac.check("Disable All Prompts at Level 60 (Max Level)" in cb_label,
             f"Checkbox label must include 'Disable All Prompts at Level 60 (Max Level)', got: {cb_label}")

    # Verify 19 Settings checkboxes + macroBox vertical geometry fits cleanly inside 458px contentBg with 0 overlaps!
    num_checks = 0
    ys = []
    for key, cb in S.mainFrame.setPanel.checks.items():
        num_checks += 1
        _, _, _, _, y_off = cb.GetPoint(cb, 1)
        ys.append((key, float(y_off)))
    ac.check(num_checks == 19, f"Expected 19 Settings checkboxes, found {num_checks}")
    ys.sort(key=lambda item: item[1], reverse=True)
    for idx in range(len(ys) - 1):
        gap = ys[idx][1] - ys[idx + 1][1]
        ac.check(gap >= 16.0, f"Settings checkbox vertical spacing overlap between {ys[idx]} and {ys[idx+1]} (gap={gap})")
    lowest_cb_bottom = abs(ys[-1][1]) + 20.0  # -356 -> bottom 376
    ac.check(lowest_cb_bottom <= 382.0, f"Lowest checkbox bottom ({lowest_cb_bottom}) must stay above macroBox top (382)!")

    # Manual `/snuggies guide` still opens the 4-step guide when explicitly requested
    slash("guide")
    ac.check(S.guideFrame is not None and S.guideFrame.IsShown(S.guideFrame) is True,
             "Explicit `/snuggies guide` must still open SnuggiesGuideFrame at Level 60")
    S.guideFrame.Hide(S.guideFrame)

    # Test opting OUT via checkbox click (unchecking suppressAtMaxLevel) -> Cozy Fire prompt resumes if desired,
    # then re-checking suppressAtMaxLevel -> immediately hides & re-suppresses!
    cb_lv60.SetChecked(cb_lv60, False)
    on_click = cb_lv60.GetScript(cb_lv60, "OnClick")
    S.lastToastAt = 0
    S.snoozeUntil = 0
    on_click(cb_lv60)
    ac.check(S.IsMaxLevelSuppressed(S) is False, "Unchecking checkbox disables Level 60 suppression")
    ac.check(S.toastFrame is not None and S.toastFrame.IsShown(S.toastFrame) is True,
             "After opting back in at Level 60, Cozy Fire prompt can appear")

    # Re-check ON -> immediately hides active toast & re-arms Level 60 suppression!
    cb_lv60.SetChecked(cb_lv60, True)
    on_click(cb_lv60)
    ac.check(S.IsMaxLevelSuppressed(S) is True, "Re-checking checkbox re-enables Level 60 suppression")
    ac.check(S.toastFrame.IsShown(S.toastFrame) is False, "Re-checking checkbox immediately hides open toast!")

    return MS.colonChecks


def run_all_tests() -> int:
    ac = AssertionCounter()
    c1 = test_levels_1_to_59_normal_prompts(ac)
    c2 = test_level60_full_suppression_and_v111_migration(ac)
    c3 = test_live_player_level_up_59_to_60_quirk(ac)
    c4 = test_manual_snuggies_ui_and_settings_checkbox(ac)
    total_colon = c1 + c2 + c3 + c4
    print(
        f"PASS: test_v112_level60_suppression.py — {ac.count} Python assertions, "
        f"{total_colon} rawequal(self, widget) C++ colon checks, "
        f"0 protected combat violations, 0 direct SetRaidTarget calls!"
    )
    return ac.count


if __name__ == "__main__":
    try:
        run_all_tests()
    except Exception as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        raise
