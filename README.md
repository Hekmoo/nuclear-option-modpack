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
