# NOAutopilot UI

Gives [NOAutopilot](https://github.com/qwerty1423/no-autopilot-mod) (qwerty1423) a control panel and HUD readout that
match [UI Plus](https://github.com/deworadityapanji-ai/UIPlus). It patches the installed mod, so NOAutopilot keeps
updating as usual. Needs NOAutopilot; UI Plus is optional. Made against NOAutopilot 6.1.2 and UI Plus 0.5.0.

## Panel (F8, or your NOAutopilot menu key)
- Each target shows the value now and the value set. Type it, use - and +, or the mouse wheel for fine steps.
- Yellow values are typed but not flown yet: press **APPLY** or Enter. Click a "now" value to copy it.
- Drag the title bar to move it. Hover a control to read what it does and its key.
- Keys do not reach the aircraft while you type, and clicks on the panel do not reach the map.
- The mouse shows while the panel is open. Until you close it (F8 again), the mouse does not look around, steer or fire.
  Switch off **Show the mouse without opening the map** to keep mouse look; the panel then needs the map open.

## Formation flying (in the panel)
Everyone in the formation needs this mod; the server does not. Only friendly players in the same match can see or join one.
- **START FORMATION** makes you the lead. Others within 5 km press **JOIN**. Up to 7 wingmen.
- The lead picks V, echelon left, echelon right or diamond, the angle and the gap to the next aircraft, also while flying.
  The angle is the one between the two arms of the V; an echelon is one of those arms.
- The lead just flies, by hand or on autopilot, and the wingmen follow turns, climbs and speed. **BREAK** frees everyone at once,
  **HAND OVER LEAD** passes the lead to slot 1.
- Joining only makes you a member; you keep flying yourself. **Engage the autopilot** and it flies your slot.
- **Move the stick or the throttle** and you have the whole aircraft at once, without a menu. Engage again to go back to the slot.
  An incoming missile does the same (can be switched off, like the stick threshold, in Configuration Manager).
- To keep up, the autopilot may use afterburner and airbrake in formation. It pulls as hard as the lead does, up to what the aircraft and the pilot can take. It cannot catch a lead at full throttle in the same aircraft: leave some power for the wingmen.
- If the lead is shot down or disconnects, the first wingman still flying takes over.
- A key for break/leave can be set in Configuration Manager; there is none by default.

## HUD
Labelled lines instead of `A5000 T270`: FUEL, ALT, V/S (climb limit, when changed), HDG, BANK, SPD, WPT, LAND, and tags for
AP, LVL CHG, GCAS OFF, JAM, FBW OFF, LEAD (with the number of wingmen) and BREAK. In formation, SLOT shows your slot, and how far you are from it while the autopilot flies it. HDG is the direction over the ground, so it can differ from the nose in wind.
Works on the flat and the 3D cockpit HUD, in the game's HUD colour. NOAutopilot's own HUD colour settings are not used.
In UI Plus's HUD editor, drag it to move it (right-click puts it back); each HUD style keeps its own place. On the 3D HUD
it follows NOAutopilot's "Stack Start" settings.

## Settings
In the game's settings under UI PLUS > AUTOPILOT, or in Configuration Manager. Both halves can be switched off, which brings
NOAutopilot's own UI back. If a NOAutopilot update changes something this mod needs, its own UI comes back by itself and the
log names what is missing.

## Building and checking
- Build: `dotnet build NOAutopilotUI.csproj -c Release -o <out> -p:BaseIntermediateOutputPath=<obj>/` (outside OneDrive).
- `tools/bindcheck`: checks a NOAutopilot / UI Plus / game version without starting the game. Run it after an update.
- `tools/preview/run.sh`: runs the panel and readout with stand-in data in an empty Unity project, checks the controls, saves pictures.
- `tools/formationtest`: the formation rules and station keeping without the game (lost messages, lost leads, turns, climbs).
- `tools/gametest/run.sh <dll> [formation]`: flies the mod in the real game; `formation` follows a stand-in lead.
