# nuclear-option-modpack

A synced Nuclear Option modpack for **NOMM Plus** (a fork of NOMM with synced modpacks).

**Subscribe:** in NOMM Plus → Packs, paste:

```
https://raw.githubusercontent.com/Hekmoo/nuclear-option-modpack/main/pack.json
```

The pack pins every mod version except the mods linked to a GitHub repository (they follow its newest release), installs mods from the NOMNOM registry (each mod's own release), ships the files the registry doesn't have under `files/`, and sets the tracked BepInEx config values. Personal settings (keybinds, window positions, paths) are not tracked.

## Files hosted here (not in the NOMNOM registry)

| Mod | What | Upstream | Licence |
|---|---|---|---|
| MeridianWorks 1.3.36 | Meridian Works 1.2.2 ported to game 0.35, with fixes | https://github.com/mosdef31/NO-Meridian-Works | CC BY 4.0; credits in `files/MeridianWorks/ATTRIBUTION.md` |
| MapMouseSelect 0.3.4.1 | Map Mouse Select 0.3.4 with the map-pan fix for game 0.35.4 | https://github.com/Metadorius/MapMouseSelect (commit 31a1481) | GPL-3.0; source changes in `sources/MapMouseSelect/` |
| legally-distinct-control 1.0.0.9.3 | falcon256's unofficial port of Ground Control (RTS) to game 0.35 (1.0.0.9-preview) with a lag fix: no ~240 ms freeze every 5 s once all features are unlocked, no "not preloaded" error flood at startup, the selection portrait is drawn once instead of every frame, and fixed map dragging and hover text. Based on Ground Control (RTS): https://github.com/simonsimme/Ground-Controll-RTS | https://github.com/falcon256/legally-distinct-control (tag v1.0.0.9-preview, commit ecb5581); our fork: https://gitlab.com/nuclear-option-mods/legally-distinct-control | Ground Control (RTS) License: source-available, non-commercial; licence in `files/legally-distinct-control/`, source in our fork |
| NuclearOption-Simple-Missile-Bomb-Tracker-and-Tac-Map-Trails 1.0.2.1 | Simple Missile & Bomb Tracker 1.0.2 with a stutter fix: it reads the game's unit list instead of searching the whole scene twice a second | https://github.com/HillMangYo/NuclearOption-_NuclearOption-Simple-Missile-Bomb-Tracker-and-Tac-Map-Trails (commit a2e5c23) | MIT; source change in `sources/MissileTracker/` |
| nvega.noautopilotui 0.2.2 | NOAutopilot UI: control panel and HUD readout for NOAutopilot in the style of UI Plus, with formation flying (F8) | made for this pack | see `files/nvega.noautopilotui/LICENSE` |
| com.nvega.rapiddragon 0.2.0 | Rapid Dragon: pallets of cruise missiles as cargo for the MC-260 Chimera and C-75 | made for this pack | - |
| bote 1.5.5.1 | Boscali Ocean Training Exercise by MinecrackTyler and contributors: player ships. Unofficial 0.35 port, multiplayer untested | https://github.com/MinecrackTyler/BoscaliOceanTrainingExercise | MIT; see `files/bote/LICENSE.md` |

## Linked mods (downloaded from the author's own release)

| Mod | What | Release | Licence |
|---|---|---|---|
| FS85C.Bullshark 1.3.1 | FS-85C Bullshark aircraft | https://github.com/deworadityapanji-ai/FS85C-Bullshark/releases/tag/v1.3.1 | Re-uploading not allowed, so it is linked |
| BepInEx.ConfigurationManager 19.1 | In-game settings window for mods | https://github.com/BepInEx/BepInEx.ConfigurationManager/releases/tag/v19.1 | LGPL-3.0; linked because the registry only has 18.4.1 |
| Debrief, always the newest release including pre-releases | In-game replay mode, records on your own PC only. NOMM Plus 5.7.0 and newer look up the newest release at every start and sync; older versions stay on the one stored in `pack.json` | https://github.com/bitrb0/Debrief/releases | no licence stated |
| nvega.si32wraith 1.1.3 | SI-32 Wraith stealth interceptor and its variant, the SR-32 Spectre spy plane (100% made by AI) | https://gitlab.com/nuclear-option-mods/si32-wraith/-/releases | MIT |
| nvega.f22merlin 0.2.2 | F-22 Merlin, a naval F-22 with swing wings (100% made by AI) | https://gitlab.com/nuclear-option-mods/f22-merlin/-/releases | MIT |

legally-distinct-control uses the same plugin id as the original Ground Control (RTS) (`com.groundcontrol.rts`, same config file). Do not install both; the pack's exclusive mode moves the original out of `plugins/`.

## Playing with a controller

Gamepad Overhaul's menu navigation starts switched off, because it clashes with UI Plus's hangar and can cut your throttle while a mouse panel is open in flight. To use it, set `GamepadMenus = true` in `BepInEx/config/ragessler.gamepadoverhaul.cfg`; the pack won't change it back. Then set UI Plus's hangar list to Vanilla and switch off its weapon and livery pickers.
