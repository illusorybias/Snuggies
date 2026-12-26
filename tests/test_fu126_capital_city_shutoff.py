#!/usr/bin/env python3
"""
FU-126 Comprehensive Lupa Test Suite — Snuggies Automatic Capital City Shutoff (v1.1.1)

Verifies:
  1. All 8 Horde & Alliance Capital Cities in WoW: Forever (Interface 16001 / 1.60.1):
     - Horde: Orgrimmar (1454, 85, 86 Cleft of Shadow), Thunder Bluff (1456, 88),
       Undercity (1458, 90), Silvermoon City (1954, 110)
     - Alliance: Stormwind City / Stormwind (1453, 84), Ironforge (1455, 87),
       Darnassus (1457, 89), The Exodar / Exodar (1947, 103)
     - Tested via BOTH C_Map.GetBestMapForUnit("player") (incl. 1..4-hop parentMapID
       traversal & cycle guard) AND GetRealZoneText() / GetZoneText() exact fallback,
       plus Interface 16001 issecretvalue() safety.
  2. Strict Forever 1.60.1 Dungeon & Non-Capital World-Inn Guardrails:
     - Forever dungeons "City of Dalaran" (Lv 33-52) & "The Drowned City" (Lv 40)
       NEVER match ("city" substring trap forbidden -> IsInCapitalCity() == false).
     - Non-capital rested world inns ("The Crossroads", "Goldshire", "Booty Bay",
       "Gadgetzan", "Razor Hill", "Brill" with IsResting() == true) stay ON (ERR-107 preserved).
  3. Full Capital City Auto-Shutoff & Open-World Resume (Horde & Alliance Parity):
     - Entering Orgrimmar / Stormwind while hosting with {rt3} diamond + open toastFrame
       immediately turns active hosting OFF (preserving saved outdoor hostEnabled), clears
       self-host {rt3} state (ERR-065 safe: 0 direct SetRaidTarget calls), hides & disarms
       toastFrame + secure overlays, blocks /s /y /w auto-invites, blocks Cozy Fire &
       Sleeping Bag stack/refresh toasts + Raid Warnings + bag-cast triggers + addon-comm
       broadcasts, informs user on `/snuggies host`, allows viewing `/snuggies` Main Hub
       with `"OFF (Capital City)"` status, and cleanly resumes outside the city.
  4. Mid-Combat Lockdown Safety (`InCombatLockdown() == true` -> `PLAYER_REGEN_ENABLED`):
     - Strict C++ protected-frame trap verifies 0 taint / 0 protected errors when entering
       or exiting a Capital City mid-combat and full secure cleanup on `PLAYER_REGEN_ENABLED`.
  5. Strict `rawequal(self, widget)` C++ colon-method proxy guard (ERR-108) & `<= 255`-byte
     macro verification across all 4,500 `SnuggiesJokes.lua` lines.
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


def build_harness():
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
        bestMapID = 1411,       -- Durotar default
        realZoneText = "Durotar",
        zoneText = "Durotar",
        mapInfo = {
            -- Outdoor zones
            [1411] = { mapID = 1411, name = "Durotar", parentMapID = 1414 },
            [1413] = { mapID = 1413, name = "The Barrens", parentMapID = 1414 },
            [1429] = { mapID = 1429, name = "Elwynn Forest", parentMapID = 1415 },
            [1434] = { mapID = 1434, name = "Stranglethorn Vale", parentMapID = 1415 },
            [1446] = { mapID = 1446, name = "Tanaris", parentMapID = 1414 },
            [1426] = { mapID = 1426, name = "Dun Morogh", parentMapID = 1415 },
            [1412] = { mapID = 1412, name = "Mulgore", parentMapID = 1414 },
            [1420] = { mapID = 1420, name = "Tirisfal Glades", parentMapID = 1415 },
            [1438] = { mapID = 1438, name = "Teldrassil", parentMapID = 1414 },
            -- Capitals & sub-maps
            [1454] = { mapID = 1454, name = "Orgrimmar", parentMapID = 1414 },
            [85]   = { mapID = 85,   name = "Orgrimmar", parentMapID = 12 },
            [86]   = { mapID = 86,   name = "Cleft of Shadow", parentMapID = 85 },
            [9001] = { mapID = 9001, name = "The Drag Micro", parentMapID = 86 },
            [9002] = { mapID = 9002, name = "Deep Micro 2", parentMapID = 9001 },
            [9003] = { mapID = 9003, name = "Deep Micro 3", parentMapID = 9002 },
            [1456] = { mapID = 1456, name = "Thunder Bluff", parentMapID = 1414 },
            [88]   = { mapID = 88,   name = "Thunder Bluff", parentMapID = 12 },
            [1458] = { mapID = 1458, name = "Undercity", parentMapID = 1415 },
            [90]   = { mapID = 90,   name = "Undercity", parentMapID = 13 },
            [1954] = { mapID = 1954, name = "Silvermoon City", parentMapID = 1415 },
            [110]  = { mapID = 110,  name = "Silvermoon City", parentMapID = 13 },
            [1453] = { mapID = 1453, name = "Stormwind City", parentMapID = 1415 },
            [84]   = { mapID = 84,   name = "Stormwind City", parentMapID = 13 },
            [9101] = { mapID = 9101, name = "Old Town Vault", parentMapID = 1453 },
            [1455] = { mapID = 1455, name = "Ironforge", parentMapID = 1415 },
            [87]   = { mapID = 87,   name = "Ironforge", parentMapID = 13 },
            [1457] = { mapID = 1457, name = "Darnassus", parentMapID = 1414 },
            [89]   = { mapID = 89,   name = "Darnassus", parentMapID = 12 },
            [1947] = { mapID = 1947, name = "The Exodar", parentMapID = 1414 },
            [103]  = { mapID = 103,  name = "The Exodar", parentMapID = 12 },
            -- Forever 1.60.1 Dungeons with "City" in name
            [9501] = { mapID = 9501, name = "City of Dalaran", parentMapID = 1415 },
            [9502] = { mapID = 9502, name = "The Drowned City", parentMapID = 1415 },
            -- Cycle stress test (non-city)
            [9901] = { mapID = 9901, name = "Mystery Cave", parentMapID = 9902 },
            [9902] = { mapID = 9902, name = "Mystery Depths", parentMapID = 9901 },
        },
        hasBagItem = true,
        bagCdStart = 0,
        bagCdDur = 0,
        nowTime = 1700000000,
        getTime = 5000.0,
        auras = {},             -- list of { name, applications, expirationTime, spellId }
        chatSent = {},
        addonMsgs = {},
        invitesSent = {},
        raidWarnings = {},
        setRaidTargetCalls = 0,
        protectedViolations = 0,
        colonChecks = 0,
        eventFrames = {},
        stateDrivers = {},
        timers = {},
        secretSentinel = SECRET_SENTINEL,
        returnSecretMap = false,
        returnSecretZone = false,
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
        w.LockHighlight = function(self) checkSelf(self, w, "LockHighlight") end
        w.UnlockHighlight = function(self) checkSelf(self, w, "UnlockHighlight") end
        w.SetTexture = function(self) checkSelf(self, w, "SetTexture") end
        w.SetColorTexture = function(self) checkSelf(self, w, "SetColorTexture") end
        w.SetTexCoord = function(self) checkSelf(self, w, "SetTexCoord") end
        w.SetVertexColor = function(self) checkSelf(self, w, "SetVertexColor") end
        w.SetJustifyH = function(self) checkSelf(self, w, "SetJustifyH") end
        w.SetJustifyV = function(self) checkSelf(self, w, "SetJustifyV") end
        w.SetWordWrap = function(self) checkSelf(self, w, "SetWordWrap") end
        w.SetTextColor = function(self) checkSelf(self, w, "SetTextColor") end
        w.SetText = function(self, t) checkSelf(self, w, "SetText"); self._text = tostring(t or "") end
        w.GetText = function(self) checkSelf(self, w, "GetText"); return self._text end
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
        if fmt == "%Y-%m-%d" then return "2026-12-26" end
        if fmt == "%H" then return "14" end
        return "2026-12-26"
    end
    _G.strsplit = function(sep, s)
        local out = {}
        local pattern = "([^" .. sep .. "]*)" .. sep .. "?"
        for part, _ in string.gmatch(s, "([^|]+)") do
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
    _G.UnitIsPVP = function() return false end
    _G.GetPVPDesired = function() return false end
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

    _G.GetRealZoneText = function()
        if MS.returnSecretZone then return SECRET_SENTINEL end
        return MS.realZoneText
    end
    _G.GetZoneText = function()
        if MS.returnSecretZone then return SECRET_SENTINEL end
        return MS.zoneText
    end
    _G.C_Map = {
        GetBestMapForUnit = function(unit)
            if unit ~= "player" then return nil end
            if MS.returnSecretMap then return SECRET_SENTINEL end
            return MS.bestMapID
        end,
        GetMapInfo = function(mapID)
            return MS.mapInfo[mapID]
        end,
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
    _G.PlaySound = function() end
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
    """
    lua.execute(setup_code)

    for fname in ("SnuggiesJokes.lua", "Snuggies.lua"):
        fpath = SNUGGIES_ROOT / fname
        code = fpath.read_text(encoding="utf-8")
        loader = lua.eval("function(src, chunkName) local fn, err = loadstring(src, chunkName); if not fn then error(err) end; return fn('Snuggies', {}) end")
        loader(code, "@" + fname)

    return lua


def run_all_tests() -> int:
    ac = AssertionCounter()
    lua = build_harness()
    S = lua.globals().Snuggies
    MS = lua.globals().__MS
    fire_event = lua.globals().__fireEvent
    flush_timers = lua.globals().__flushTimers
    slash = lua.eval("function(msg) SlashCmdList['SNUGGIES'](msg) end")

    ac.check(S.VERSION == "1.1.1", f"Expected S.VERSION == '1.1.1', got {S.VERSION}")
    fire_event("PLAYER_LOGIN")
    fire_event("PLAYER_ENTERING_WORLD")

    # =========================================================================
    # 1. All 8 Horde & Alliance Capital Cities (uiMapID, parentMapID hops & ZoneText)
    # =========================================================================
    capital_map_cases = [
        # Horde
        (1454, "Durotar", "Orgrimmar"),
        (85,   "Durotar", "Orgrimmar"),
        (86,   "Cleft of Shadow", "Orgrimmar"),     # 1-hop parent traversal 86 -> 85
        (9001, "The Drag Micro", "Orgrimmar"),      # 2-hop parent traversal 9001 -> 86 -> 85
        (9002, "Deep Micro 2", "Orgrimmar"),        # 3-hop parent traversal
        (9003, "Deep Micro 3", "Orgrimmar"),        # 4-hop parent traversal
        (1456, "Mulgore", "Thunder Bluff"),
        (88,   "Mulgore", "Thunder Bluff"),
        (1458, "Tirisfal Glades", "Undercity"),
        (90,   "Tirisfal Glades", "Undercity"),
        (1954, "Eversong Woods", "Silvermoon City"),
        (110,  "Eversong Woods", "Silvermoon City"),
        # Alliance
        (1453, "Elwynn Forest", "Stormwind City"),
        (84,   "Elwynn Forest", "Stormwind City"),
        (9101, "Old Town Vault", "Stormwind City"), # 1-hop parent traversal 9101 -> 1453
        (1455, "Dun Morogh", "Ironforge"),
        (87,   "Dun Morogh", "Ironforge"),
        (1457, "Teldrassil", "Darnassus"),
        (89,   "Teldrassil", "Darnassus"),
        (1947, "Azuremyst Isle", "The Exodar"),
        (103,  "Azuremyst Isle", "The Exodar"),
    ]
    for map_id, fake_zone, expected_city in capital_map_cases:
        MS.bestMapID = map_id
        MS.realZoneText = fake_zone
        MS.zoneText = fake_zone
        in_city, city_name = S.IsInCapitalCity(S)
        ac.check(in_city is True, f"uiMapID {map_id} should detect capital city {expected_city}")
        ac.check(city_name == expected_city, f"uiMapID {map_id} expected {expected_city}, got {city_name}")

    # Zone text fallback when C_Map.GetBestMapForUnit("player") is nil or unmapped
    zone_name_cases = [
        ("Orgrimmar", "Orgrimmar"),
        ("  orgrimmar  ", "Orgrimmar"),
        ("Thunder Bluff", "Thunder Bluff"),
        ("UNDERCITY", "Undercity"),
        ("Silvermoon City", "Silvermoon City"),
        ("Stormwind City", "Stormwind City"),
        ("Stormwind", "Stormwind City"),
        ("Ironforge", "Ironforge"),
        ("Darnassus", "Darnassus"),
        ("The Exodar", "The Exodar"),
        ("Exodar", "The Exodar"),
    ]
    for raw_zone, expected_city in zone_name_cases:
        MS.bestMapID = None
        MS.realZoneText = raw_zone
        MS.zoneText = ""
        in_city, city_name = S.IsInCapitalCity(S)
        ac.check(in_city is True, f"GetRealZoneText '{raw_zone}' must detect {expected_city}")
        ac.check(city_name == expected_city, f"Expected {expected_city} for '{raw_zone}', got {city_name}")

        # Also test GetZoneText fallback when GetRealZoneText returns ""
        MS.realZoneText = ""
        MS.zoneText = raw_zone
        in_city2, city_name2 = S.IsInCapitalCity(S)
        ac.check(in_city2 is True, f"GetZoneText fallback '{raw_zone}' must detect {expected_city}")
        ac.check(city_name2 == expected_city, f"Expected {expected_city} via GetZoneText, got {city_name2}")

    # Interface 16001 secret value safety on map / zone APIs
    MS.returnSecretMap = True
    MS.returnSecretZone = False
    MS.realZoneText = "Orgrimmar"
    in_sec_city, sec_name = S.IsInCapitalCity(S)
    ac.check(in_sec_city is True and sec_name == "Orgrimmar", "Secret mapID should fall back cleanly to GetRealZoneText")
    MS.returnSecretZone = True
    in_both_sec, _ = S.IsInCapitalCity(S)
    ac.check(in_both_sec is False, "Secret mapID + secret zoneText must never throw and return false")
    MS.returnSecretMap = False
    MS.returnSecretZone = False

    # =========================================================================
    # 2. Forever 1.60.1 Dungeons ("City of Dalaran", "The Drowned City") &
    #    Non-Capital Rested World Inns Stay ON (ERR-107 Preserved)
    # =========================================================================
    non_capital_cases = [
        # Forever 1.60.1 Dungeons containing "City"
        (9501, "City of Dalaran", False),
        (9502, "The Drowned City", False),
        (None, "City of Dalaran", False),
        (None, "The Drowned City", False),
        (None, "Lower City", False),
        (None, "Ruins of Capital City", False),
        # Non-capital world inns (IsResting() == true!)
        (1413, "The Crossroads", True),
        (1413, "Crossroads", True),
        (1429, "Goldshire", True),
        (1434, "Booty Bay", True),
        (1446, "Gadgetzan", True),
        (1411, "Razor Hill", True),
        (1420, "Brill", True),
        # Open world zones & cyclic map graph
        (1411, "Durotar", False),
        (1429, "Elwynn Forest", False),
        (1426, "Dun Morogh", False),
        (1412, "Mulgore", False),
        (1438, "Teldrassil", False),
        (None, "Mount Hyjal", False),
        (9901, "Mystery Cave", False),
    ]
    for map_id, z_name, resting in non_capital_cases:
        MS.bestMapID = map_id
        MS.realZoneText = z_name
        MS.zoneText = z_name
        MS.isResting = resting
        in_city, city_name = S.IsInCapitalCity(S)
        ac.check(in_city is False and city_name is None, f"Non-capital '{z_name}' (map={map_id}, resting={resting}) must NOT be treated as a Capital City!")

    # Verify ERR-107 world-inn behavior stays ON in The Crossroads & Goldshire with IsResting() == true
    for inn_map, inn_zone, fac in ((1413, "The Crossroads", "Horde"), (1429, "Goldshire", "Alliance"), (1434, "Booty Bay", "Horde")):
        MS.faction = fac
        MS.bestMapID = inn_map
        MS.realZoneText = inn_zone
        MS.zoneText = inn_zone
        MS.isResting = True
        MS.hasBagItem = True
        MS.bagCdStart = 0
        MS.bagCdDur = 0
        fire_event("ZONE_CHANGED_NEW_AREA")
        fire_event("PLAYER_UPDATE_RESTING")
        S.ToggleHostMode(S, True)
        in_inn_city, _ = S.IsInCapitalCity(S)
        inn_paused, _ = S.IsAutoPaused(S)
        ac.check(in_inn_city is False, f"{inn_zone} must not be a capital city")
        ac.check(inn_paused is False, f"{inn_zone} rested inn must NOT auto-pause Snuggies")
        ac.check(S.IsHostActive(S) is True, f"{inn_zone} rested inn must keep Host Mode active")
        ac.check(S.IsHostingActive(S) is True, f"{inn_zone} IsHostingActive alias must be true")

        # Polite /s auto-invite works at rested world inn
        before_inv = len(MS.invitesSent)
        S.recentInvited = lua.table()
        S.claimedRequests = lua.table()
        fire_event("CHAT_MSG_SAY", "inv for snuggies pls ty", f"Seeker{fac}-Forever")
        flush_timers()
        ac.check(len(MS.invitesSent) == before_inv + 1, f"Rested world inn {inn_zone} must still auto-invite polite /s requests (ERR-107)")

    # =========================================================================
    # 3. Full Lifecycle Test: Hosting Outdoors -> Entering Orgrimmar & Stormwind ->
    #    Full City Suppression -> Hub "OFF (Capital City)" -> Open-World Resume
    # =========================================================================
    lifecycle_matrix = [
        ("Horde",    1411, "Durotar",       1454, "Orgrimmar",      "ZONE_CHANGED_NEW_AREA"),
        ("Alliance", 1429, "Elwynn Forest", 1453, "Stormwind City", "PLAYER_UPDATE_RESTING"),
    ]
    for fac, out_map, out_zone, city_map, city_zone, entry_event in lifecycle_matrix:
        MS.faction = fac
        MS.bestMapID = out_map
        MS.realZoneText = out_zone
        MS.zoneText = out_zone
        MS.isResting = False
        MS.inGroup = False
        MS.numGroupMembers = 0
        MS.hasBagItem = True
        MS.bagCdStart = 0
        MS.bagCdDur = 0
        MS.raidTargetPlayer = 3
        fire_event("ZONE_CHANGED_NEW_AREA")

        # Arm active outdoor hosting + {rt3} diamond + open Host Invite toast + open Main Hub
        S.ArmBagDown(S, 5)
        S._manualHostOverride = True
        S._hostDiamondApplied = True
        S._manualHostDiamondArmed = True
        S.ShowHostInviteToast(S, True)
        if not (S.mainFrame and S.mainFrame.IsShown(S.mainFrame)):
            S.ToggleMainUI(S)

        ac.check(S.IsHostActive(S) is True, f"Outdoor {out_zone} host must be active before entering {city_zone}")
        ac.check(S.toastFrame.IsShown(S.toastFrame) is True, f"Toast must be shown outdoors in {out_zone}")
        ac.check(S.toastSecureBtn.IsShown(S.toastSecureBtn) is True, f"Toast secure overlay must be shown outdoors in {out_zone}")
        ac.check(S.toastSecureBtn.GetAttribute(S.toastSecureBtn, "macrotext") != "", "Toast secure macrotext must be armed outdoors")
        ac.check(S.hubAskSecureBtn.IsShown(S.hubAskSecureBtn) is True, "Hub secure ask button must be shown outdoors")

        # Now walk into Capital City (Orgrimmar / Stormwind City)!
        MS.bestMapID = city_map
        MS.realZoneText = city_zone
        MS.zoneText = city_zone
        MS.isResting = True
        invites_before = len(MS.invitesSent)
        chat_before = len(MS.chatSent)
        addon_before = len(MS.addonMsgs)
        rw_before = len(MS.raidWarnings)

        fire_event(entry_event)

        # Verify immediate shutoff
        in_cap_now, cap_nm_now = S.IsInCapitalCity(S)
        ac.check(in_cap_now is True and cap_nm_now == city_zone, f"Must detect {city_zone}, got {in_cap_now}/{cap_nm_now}")
        ac.check(S.IsHostActive(S) is False, f"IsHostActive must be FALSE inside {city_zone}")
        ac.check(S.IsHostingActive(S) is False, f"IsHostingActive must be FALSE inside {city_zone}")
        paused, pause_reason = S.IsAutoPaused(S)
        ac.check(paused is True and pause_reason == "Capital City", f"IsAutoPaused must report 'Capital City', got {paused}/{pause_reason}")
        ac.check(S._manualHostOverride is False, "_manualHostOverride must clear on entering Capital City")
        ac.check(S.bagDownUntil == 0, "bagDownUntil must reset to 0 on entering Capital City")
        ac.check(S.hostedCurrentGroup is False, "hostedCurrentGroup must clear on entering Capital City")
        # Saved outdoor preference preserved!
        db = S.EnsureDB(S)
        ac.check(db.settings.hostEnabled is True, f"Saved outdoor db.settings.hostEnabled preference must be preserved while in {city_zone}")

        # Verify {rt3} self-host diamond state cleared cleanly with 0 direct SetRaidTarget calls (ERR-065)
        ac.check(S._hostDiamondApplied is False, "_hostDiamondApplied must clear on entering Capital City")
        ac.check(S._manualHostDiamondArmed is False, "_manualHostDiamondArmed must clear on entering Capital City")
        ac.check(S._wasHostingDiamond is False, "_wasHostingDiamond must clear on entering Capital City")
        ac.check(S._pendingClearDiamond is False, "_pendingClearDiamond must clear with zero toast")
        ac.check(MS.setRaidTargetCalls == 0, "ERR-065: must make 0 direct SetRaidTarget() Lua calls")

        # Verify toastFrame hidden & all 4 UIParent secure buttons disarmed
        ac.check(S.toastFrame.IsShown(S.toastFrame) is False, f"toastFrame must immediately hide in {city_zone}")
        for sec_key in ("toastSecureBtn", "hubHostToggleSecureBtn", "hubBagDownSecureBtn", "hubAskSecureBtn"):
            sec_btn = S[sec_key]
            ac.check(sec_btn is not None, f"{sec_key} should exist")
            ac.check(sec_btn.IsShown(sec_btn) is False, f"{sec_key} must be hidden in {city_zone}")
            ac.check(sec_btn.GetAttribute(sec_btn, "macrotext") == "", f"{sec_key} macrotext must be disarmed in {city_zone}")
            ac.check(sec_btn.GetAttribute(sec_btn, "macrotext1") == "", f"{sec_key} macrotext1 must be disarmed in {city_zone}")
            ac.check(MS.stateDrivers[sec_btn] is None, f"{sec_key} state driver must be unregistered in {city_zone}")

        # Verify /s, /y, /w keyword requests produce ZERO auto-invites & ZERO whispers in Capital City
        S.recentInvited = lua.table()
        S.claimedRequests = lua.table()
        fire_event("CHAT_MSG_SAY", "inv", "CityBeggarA-Forever")
        fire_event("CHAT_MSG_SAY", "can i get a snuggie invite pls?", "CityBeggarB-Forever")
        fire_event("CHAT_MSG_YELL", "LF snuggies sleeping bag!", "CityBeggarC-Forever")
        fire_event("CHAT_MSG_WHISPER", "snuggies inv", "CityBeggarD-Forever")
        flush_timers()
        ac.check(len(MS.invitesSent) == invites_before, f"0 auto-invites allowed in {city_zone}")
        ac.check(len(MS.chatSent) == chat_before, f"0 automated whispers/chats allowed in {city_zone}")

        # Verify Cozy Fire, Sleeping Bag stacks (1/3 -> 2/3 -> 3/3), <15m expiring buff, bag cast & party join fire ZERO toasts/RaidWarnings/broadcasts
        MS.auras = lua.table_from([
            { "name": "Cozy Fire", "applications": 1, "expirationTime": MS.getTime + 300, "spellId": 7353 },
            { "name": "Well-Rested", "applications": 3, "expirationTime": MS.getTime + 600, "spellId": 429959 },
        ], recursive=True)
        S.lastToastAt = 0
        S.snoozeUntil = 0
        fire_event("UNIT_AURA", "player")
        S.EvaluatePlayerBuffs(S)
        fire_event("UNIT_SPELLCAST_SUCCEEDED", "player", "cast-1", 429961)
        MS.bagCdStart = MS.getTime
        MS.bagCdDur = 7200
        MS.getTime = MS.getTime + 1.0
        fire_event("BAG_UPDATE_COOLDOWN")
        MS.inGroup = True
        MS.numGroupMembers = 2
        fire_event("GROUP_ROSTER_UPDATE")
        S.BroadcastSelfStats(S)
        S.BroadcastClaim(S, "Someone")
        fire_event("CHAT_MSG_ADDON", "SNUGGIES", "PING", "GUILD", "GuildMate-Forever")
        flush_timers()

        ac.check(S.toastFrame.IsShown(S.toastFrame) is False, f"0 toasts may open during aura/bag/party/comm activity in {city_zone}")
        ac.check(len(MS.raidWarnings) == rw_before, f"0 Raid Warnings may fire in {city_zone}")
        ac.check(len(MS.addonMsgs) == addon_before, f"0 addon-comm host/stat broadcasts may fire in {city_zone}")

        # Reset bag CD & group back to solo
        MS.bagCdStart = 0
        MS.bagCdDur = 0
        MS.inGroup = False
        MS.numGroupMembers = 0
        MS.auras = lua.table()
        fire_event("GROUP_ROSTER_UPDATE")

        # Verify `/snuggies host`, `/snuggies ask`, `/snuggies say` in town keep Snuggies OFF & inform user
        msg_count_before = len(lua.globals().DEFAULT_CHAT_FRAME.messages)
        slash("host")
        ac.check(S.IsHostActive(S) is False, f"/snuggies host in {city_zone} must keep active hosting OFF")
        last_msg = lua.globals().DEFAULT_CHAT_FRAME.messages[len(lua.globals().DEFAULT_CHAT_FRAME.messages)]
        ac.check("Capital Cities" in last_msg, f"/snuggies host in {city_zone} must inform user, got: {last_msg}")

        slash("ask")
        slash("say")
        ac.check(S.toastFrame.IsShown(S.toastFrame) is False, f"/snuggies ask & say must not pop toast inside {city_zone}")

        # Verify `/snuggies` Main Hub & `/snuggies status` display `"OFF (Capital City)"`
        ac.check(S.mainFrame.IsShown(S.mainFrame) is True, "Main Hub must stay viewable in Capital City")
        hub_status = S.mainFrame.statusText.GetText(S.mainFrame.statusText)
        ac.check("OFF (Capital City)" in hub_status, f"Hub statusText must contain 'OFF (Capital City)', got: {hub_status}")

        slash("status")
        status_msg = lua.globals().DEFAULT_CHAT_FRAME.messages[len(lua.globals().DEFAULT_CHAT_FRAME.messages)]
        ac.check("OFF (Capital City)" in status_msg, f"/snuggies status must show 'OFF (Capital City)', got: {status_msg}")
        ac.check(len(lua.globals().DEFAULT_CHAT_FRAME.messages) > msg_count_before, "Chat output recorded")

        # Now EXIT Capital City back into the open world!
        MS.bestMapID = out_map
        MS.realZoneText = out_zone
        MS.zoneText = out_zone
        MS.isResting = False
        MS.raidTargetPlayer = 0
        fire_event("ZONE_CHANGED_NEW_AREA")

        in_cap_after, _ = S.IsInCapitalCity(S)
        ac.check(in_cap_after is False, f"Exited {city_zone} into {out_zone}: IsInCapitalCity must be false")
        ac.check(S.IsHostActive(S) is True, f"Outdoor Host Mode must automatically resume in {out_zone}")
        resumed_hub_status = S.mainFrame.statusText.GetText(S.mainFrame.statusText)
        ac.check("OFF (Capital City)" not in resumed_hub_status, f"Hub status must clear 'OFF (Capital City)' in {out_zone}, got: {resumed_hub_status}")
        ac.check(S.hubAskSecureBtn.IsShown(S.hubAskSecureBtn) is True, f"Hub secure overlay must re-arm upon returning to {out_zone}")

        # Confirm `/s` auto-invite & campfire refresh toast resume cleanly outdoors
        inv_out_before = len(MS.invitesSent)
        fire_event("CHAT_MSG_SAY", "snuggies inv pls!", f"OutdoorCamper{fac}-Forever")
        flush_timers()
        ac.check(len(MS.invitesSent) == inv_out_before + 1, f"Outdoor auto-invite must resume cleanly in {out_zone}")

        MS.auras = lua.table_from([
            { "name": "Cozy Fire", "applications": 1, "expirationTime": MS.getTime + 300, "spellId": 7353 },
        ], recursive=True)
        S.bagDownUntil = 0
        S.lastToastAt = 0
        S.snoozeUntil = 0
        S.EvaluatePlayerBuffs(S)
        ac.check(S.toastFrame.IsShown(S.toastFrame) is True, f"Outdoor Cozy Fire refresh toast must resume cleanly in {out_zone}")
        S.toastFrame.Hide(S.toastFrame)
        MS.auras = lua.table()

    # =========================================================================
    # 4. Mid-Combat Capital City Entry & Exit (`InCombatLockdown() == true`)
    # =========================================================================
    MS.faction = "Horde"
    MS.bestMapID = 1411
    MS.realZoneText = "Durotar"
    MS.zoneText = "Durotar"
    MS.isResting = False
    MS.inCombat = False
    fire_event("ZONE_CHANGED_NEW_AREA")

    # Open toast + Main Hub out of combat so all 4 UIParent secure overlays are live with [combat] hide; show drivers
    S.ShowRefreshToast(S, True, None, "ask")
    if not S.mainFrame.IsShown(S.mainFrame):
        S.ToggleMainUI(S)
    ac.check(S.toastFrame.IsShown(S.toastFrame) is True, "Pre-combat toast shown")
    ac.check(S.toastSecureBtn.IsShown(S.toastSecureBtn) is True, "Pre-combat toastSecureBtn shown")
    ac.check(MS.stateDrivers[S.toastSecureBtn] is not None, "Pre-combat [combat] hide; show state driver active")

    # Enter combat outdoors, queue a post-combat `/snug s` & `_pendingClearDiamond`, then run across border into Orgrimmar MID-COMBAT!
    MS.inCombat = True
    fire_event("PLAYER_REGEN_DISABLED")
    slash("say")
    S._pendingClearDiamond = True
    ac.check(S._pendingPostCombatSayMode is not None, "Post-combat say queued outdoors")

    MS.bestMapID = 1454
    MS.realZoneText = "Orgrimmar"
    MS.zoneText = "Orgrimmar"
    MS.isResting = True
    fire_event("ZONE_CHANGED")
    fire_event("ZONE_CHANGED_INDOORS")

    ac.check(MS.protectedViolations == 0, "0 protected C++ violations when entering Capital City during InCombatLockdown()!")
    in_cap_combat, _ = S.IsInCapitalCity(S)
    ac.check(in_cap_combat is True, "Capital City detected mid-combat")
    ac.check(S.IsHostActive(S) is False, "Hosting disabled mid-combat in Capital City")
    ac.check(S._pendingCapitalCityDisarm is True, "_pendingCapitalCityDisarm queued during combat")
    ac.check(S._pendingPostCombatSayMode is None, "Pending post-combat say cleared on city entry")
    ac.check(S._pendingClearDiamond is False, "Pending clear-diamond toast cleared on city entry")
    # State driver MUST remain untouched in combat (Blizzard's [combat] hide; show driver hides it safely in C++)
    ac.check(MS.stateDrivers[S.toastSecureBtn] is not None, "State driver untouched during combat lockdown")

    # Drop combat inside Orgrimmar -> PLAYER_REGEN_ENABLED completes secure disarm with 0 taint!
    MS.inCombat = False
    fire_event("PLAYER_REGEN_ENABLED")
    flush_timers()

    ac.check(MS.protectedViolations == 0, "0 protected violations on PLAYER_REGEN_ENABLED cleanup")
    ac.check(S._pendingCapitalCityDisarm is False, "_pendingCapitalCityDisarm flushed on PLAYER_REGEN_ENABLED")
    ac.check(S.toastFrame.IsShown(S.toastFrame) is False, "toastFrame remains hidden after combat ends in Orgrimmar")
    for sec_key in ("toastSecureBtn", "hubHostToggleSecureBtn", "hubBagDownSecureBtn", "hubAskSecureBtn"):
        sec_btn = S[sec_key]
        ac.check(sec_btn.IsShown(sec_btn) is False, f"{sec_key} hidden after PLAYER_REGEN_ENABLED in Orgrimmar")
        ac.check(sec_btn.GetAttribute(sec_btn, "macrotext") == "", f"{sec_key} macrotext cleared after PLAYER_REGEN_ENABLED")
        ac.check(MS.stateDrivers[sec_btn] is None, f"{sec_key} state driver unregistered after PLAYER_REGEN_ENABLED")

    # Now enter combat inside Orgrimmar and kite OUT into Durotar mid-combat -> verify deferred resume on PLAYER_REGEN_ENABLED
    MS.inCombat = True
    fire_event("PLAYER_REGEN_DISABLED")
    MS.bestMapID = 1411
    MS.realZoneText = "Durotar"
    MS.zoneText = "Durotar"
    MS.isResting = False
    fire_event("ZONE_CHANGED")
    ac.check(MS.protectedViolations == 0, "0 protected violations when exiting Capital City during combat")
    ac.check(S._pendingCapitalCityResume is True, "_pendingCapitalCityResume queued when exiting city in combat")

    MS.inCombat = False
    fire_event("PLAYER_REGEN_ENABLED")
    flush_timers()
    ac.check(MS.protectedViolations == 0, "0 protected violations on post-combat outdoor resume")
    ac.check(S._pendingCapitalCityResume is False, "_pendingCapitalCityResume flushed on PLAYER_REGEN_ENABLED")
    ac.check(S.IsHostActive(S) is True, "Outdoor Host Mode resumed after combat ended outside city")
    ac.check(S.hubAskSecureBtn.IsShown(S.hubAskSecureBtn) is True, "Hub secure overlay re-armed after post-combat outdoor resume")

    # =========================================================================
    # 5. Strict `<= 255`-Byte Macro Audit & C++ Widget Colon-Call Count
    # =========================================================================
    macro_audit_fn = lua.eval(r"""
    function()
        local S = _G.Snuggies
        local MS = _G.__MS
        MS.hasTarget = true
        MS.targetIsSelf = false
        MS.raidTargetPlayer = 0
        local checked = 0
        local maxLen = 0
        local bank = _G.SnuggiesJokes
        assert(type(bank) == "table", "SnuggiesJokes bank must be loaded")

        local function checkMacro(m, tag)
            assert(type(m) == "string" and m ~= "", "Empty macro for " .. tag)
            assert(#m <= 255, "Macro exceeded 255 bytes (" .. tostring(#m) .. ") for " .. tag .. ": " .. m)
            if #m > maxLen then maxLen = #m end
            checked = checked + 1
        end

        for _, ch in ipairs({ "SAY", "GENERAL", "PARTY" }) do
            S:SetShoutChatChannel(ch, true)
            for i = 1, #bank.CHEEKY_ASK_LINES do
                local m = S:GetChatMacroForChannel(bank.CHEEKY_ASK_LINES[i], ch, "SAY")
                checkMacro(m, "ASK:" .. ch .. ":" .. i)
            end
            for i = 1, #bank.HOST_INVITE_LINES do
                MS.raidTargetPlayer = 0
                local rawM = S:GetChatMacroForChannel(bank.HOST_INVITE_LINES[i], ch, "SAY", 40)
                local m = S:WithHostDiamondMacro(rawM)
                assert(not string.find(rawM, "[\r\n]"), "Newline inside chat body!")
                checkMacro(m, "HOST_INV:" .. ch .. ":" .. i)
            end
            for i = 1, #bank.HOST_LEAVE_LINES do
                MS.raidTargetPlayer = 3
                local rawM = S:GetChatMacroForChannel(bank.HOST_LEAVE_LINES[i], ch, "SAY", 40)
                local m = S:WithClearDiamondMacro(rawM)
                checkMacro(m, "HOST_LEAVE:" .. ch .. ":" .. i)
            end
        end
        return checked, maxLen
    end
    """)
    macros_checked, max_macro_len = macro_audit_fn()
    ac.check(macros_checked == 6000, f"Expected 6,000 macro combinations audited, got {macros_checked}")
    ac.check(max_macro_len <= 255, f"Expected max macro length <= 255, got {max_macro_len}")
    ac.check(MS.colonChecks > 1500, f"Expected > 1,500 rawequal(self, widget) colon checks, got {MS.colonChecks}")

    # =========================================================================
    # 6. Fresh Login / Reload Directly Inside a Capital City + All 11 Toast Kinds Blocked
    # =========================================================================
    lua2 = build_harness()
    S2 = lua2.globals().Snuggies
    MS2 = lua2.globals().__MS
    fire2 = lua2.globals().__fireEvent
    flush2 = lua2.globals().__flushTimers

    MS2.faction = "Alliance"
    MS2.bestMapID = 1453
    MS2.realZoneText = "Stormwind City"
    MS2.zoneText = "Stormwind City"
    MS2.isResting = True
    MS2.hasBagItem = True
    fire2("PLAYER_LOGIN")
    fire2("PLAYER_ENTERING_WORLD")
    flush2()

    in_sw, sw_name = S2.IsInCapitalCity(S2)
    ac.check(in_sw is True and sw_name == "Stormwind City", "Fresh login inside Stormwind City detected")
    ac.check(S2.IsHostActive(S2) is False, "Fresh login inside Stormwind City keeps Host OFF")
    ac.check(len(MS2.addonMsgs) == 0, "Fresh login inside Stormwind City sends 0 5s BroadcastSelfStats messages")
    ac.check(len(lua2.globals().DEFAULT_CHAT_FRAME.messages) == 0, "Fresh login inside Stormwind City prints 0 Auto-Mode spam messages")

    # Explicitly invoke every toast producer while inside Stormwind City -> ALL must stay hidden/disarmed
    S2.ShowRefreshToast(S2, False, 300, None)
    S2.ShowRefreshToast(S2, True, 300, "ask")
    S2.ShowHostInviteToast(S2, True)
    S2.ShowThankYouToast(S2, True)
    S2.ShowLeavePartyToast(S2, True, False)
    S2.ShowFarewellToast(S2, True, False)
    S2.ShowRestedStackJokeToast(S2, 1, True)
    S2.ShowRestedStackJokeToast(S2, 2, True)
    S2.ShowRestedStackJokeToast(S2, 3, True)
    S2.ShowClearDiamondToast(S2, "Test")
    S2.ShowToast(S2, "Redirect/Suggest Test", "Body", "OK", "/say test", "Dismiss", None, None)
    ac.check(S2.toastFrame is None or S2.toastFrame.IsShown(S2.toastFrame) is False, "All 11 toast kinds blocked inside Stormwind City")
    ac.check(S2.toastSecureBtn is None or S2.toastSecureBtn.IsShown(S2.toastSecureBtn) is False, "toastSecureBtn never shown inside Stormwind City")

    total_colon = MS.colonChecks + MS2.colonChecks
    print(
        f"PASS: test_fu126_capital_city_shutoff.py — {ac.count} Python assertions, "
        f"{macros_checked} <=255B macros audited (max={max_macro_len}B), "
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
