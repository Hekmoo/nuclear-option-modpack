# nuclear-option-modpack

A synced Nuclear Option modpack for **NOMM Plus** (a fork of NOMM with synced modpacks).

**Subscribe:** in NOMM Plus → Packs, paste:

```
https://raw.githubusercontent.com/Hekmoo/nuclear-option-modpack/main/pack.json
```

The pack pins every mod version, installs mods from the NOMNOM registry (each mod's own release), ships the files the registry doesn't have under `files/`, and sets the tracked BepInEx config values. Personal settings (keybinds, window positions, paths) are not tracked.

## Files hosted here (not in the NOMNOM registry)

| Mod | What | Upstream | Licence |
|---|---|---|---|
| MeridianWorks 1.3.35 | Meridian Works 1.2.2 ported to game 0.35 | https://github.com/mosdef31/NO-Meridian-Works | CC BY 4.0; credits in `files/MeridianWorks/ATTRIBUTION.md` |
| MapMouseSelect 0.3.4.1 | Map Mouse Select 0.3.4 with the map-pan fix for game 0.35.4 | https://github.com/Metadorius/MapMouseSelect (commit 31a1481) | GPL-3.0; source changes in `sources/MapMouseSelect/` |
| legally-distinct-control 1.0.0.9.1 | falcon256's unofficial port of Ground Control (RTS) to game 0.35 (1.0.0.9-preview) with a lag fix: no ~240 ms freeze every 5 s once all features are unlocked, no "not preloaded" error flood at startup. Based on Ground Control (RTS): https://github.com/simonsimme/Ground-Controll-RTS | https://github.com/falcon256/legally-distinct-control (tag v1.0.0.9-preview, commit ecb5581) | Ground Control (RTS) License: source-available, non-commercial; source changes and licence in `sources/legally-distinct-control/` |
| nvega.noautopilotui 0.2.0 | NOAutopilot UI: control panel and HUD readout for NOAutopilot in the style of UI Plus, with formation flying (F8) | made for this pack | see `files/nvega.noautopilotui/LICENSE` |
| com.nvega.rapiddragon 0.2.0 | Rapid Dragon: pallets of cruise missiles as cargo for the MC-260 Chimera and C-75 | made for this pack | - |
| Debrief 0.10.0 | In-game replay mode, records on your own PC only | by its author, shared as a zip | no licence stated |

## Linked mods (downloaded from the author's own release)

| Mod | What | Release | Licence |
|---|---|---|---|
| FS85C.Bullshark 1.3.1 | FS-85C Bullshark aircraft | https://github.com/deworadityapanji-ai/FS85C-Bullshark/releases/tag/v1.3.1 | Re-uploading not allowed, so it is linked |
| nvega.si32wraith 1.0.1 | SI-32 Wraith, a Mach 3 stealth interceptor (100% made by AI) | https://gitlab.com/nuclear-option-mods/si32-wraith/-/releases/v1.0.1 | MIT |

legally-distinct-control uses the same plugin id as the original Ground Control (RTS) (`com.groundcontrol.rts`, same config file). Do not install both; the pack's exclusive mode moves the original out of `plugins/`.
