# Client CVars: Gameplay & Equipment

*Client CVars are saved in the player's personal config and persist across sessions. Many are accessible through the in-game Options menu.*

![Most client cvars are in Options.](images/commands/options.png)

---

## Gameplay

| CVar | Default | Description |
| --- | --- | --- |
| **_ttt_spectator_mode** | 0 | Stay in spectator mode for the entire session (never spawn as a player). |
| **spec_autodirector** | 0 | Auto Director in the spectator Options menu. While spectating, let the auto director pick who to watch and the camera mode (chase for fights, first person for gunfire and body searches). Cycling players or picking a camera mode yourself turns it off. |
| **ttt_avoid_detective** | 0 | Request to not be selected as detective. The server may override this if there are too few eligible players. |
| **ttt_show_join_info** | 1 | Show the server's info and the map's guide when you join. 0 = don't open them, they are still on the pause menu. The "Never show info on join" box on those screens sets it too. |
| **ttt_use_toggles_laser** | 0 | If carrying a Laser Sight, double-tapping **+use** within 0.25s (with nothing activated by either press) toggles it, same as **ttt_toggle_laser**. |
| **_dna_auto** | 1 | Automatically repeat DNA scanner scans when the scanner recharges. |
| **_radar_auto** | 1 | Automatically repeat radar scans when the radar recharges. |
| **ttt_model_arctic, ttt_model_guerilla, ttt_model_leet, ttt_model_terror** | (empty) | The folder of a player model (in models/player) to see in place of that built-in model. Empty is the built-in model and * a random model each round, with a random skin. Set it from the Player Models and Skins dialog in the Gameplay settings, which only offers models that fit. |
| **ttt_skin_arctic, ttt_skin_guerilla, ttt_skin_leet, ttt_skin_terror** | (empty) | The skin folder to see on that model, a skin of the model picked in the matching ttt_model cvar. Empty is no skin and * a random skin (or none) each round. Ignored when a map forces a look or the server sets ttt_allow_client_looks 0. |
| **ttt_mute_team** | 0 | Mute settings for voice chat. 0 = mute nobody. 1 = mute living players (useful when spectating). 2 = mute all players. 3 = mute spectators. |

---

## Equipment

| CVar | Default | Description |
| --- | --- | --- |
| **ttt_equipment_sorting** | 0 | Sort order for the equipment purchase menu's icon grid. 0 = Default (original order, with passive items always first). 1 = Name (alphabetical, by translated display name). 2 = Slot (grouped by equipment slot, with passive items always first). Settable via the "Sort By" dropdown in the equipment menu. |
| **ttt_equipment_ascending** | 1 | Sort direction for the equipment purchase menu. 1 = ascending, 0 = descending. Passive items keep a fixed relative order regardless of this setting when **ttt_equipment_sorting** is 0 or 2. Settable via the direction toggle button next to the "Sort By" dropdown. |
| **ttt_equipment_hide_unbuyable** | 0 | When enabled, items you cannot currently purchase (ineligible, out of credits, or out of stock) are moved to the bottom of the equipment menu's icon grid instead of being interspersed with buyable items. |
