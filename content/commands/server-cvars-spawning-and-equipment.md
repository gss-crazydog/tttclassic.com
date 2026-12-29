# Server CVars: Spawning & Equipment

## Starting Equipment

| CVar | Default | Description |
| --- | --- | --- |
| **ttt_starting_equipment** | weapon_crowbar weapon_unarmed weapon_magwrench | Space-separated list of weapon/item classnames every player is given when they spawn into a round, regardless of role. |
| **ttt_starting_equipment_innocent** | (empty) | Space-separated list of additional weapon/item classnames given to a player once they're assigned the innocent role, on top of ttt_starting_equipment. |
| **ttt_starting_equipment_traitor** | (empty) | Space-separated list of additional weapon/item classnames given to a player once they're assigned the traitor role, on top of ttt_starting_equipment. |
| **ttt_starting_equipment_detective** | weapon_scanner | Space-separated list of additional weapon/item classnames given to a player once they're assigned the detective role, on top of ttt_starting_equipment. Detectives also always receive body armor regardless of this list. |

ttt_starting_equipment is only used when the map itself has no game_player_equip entities. A map that places its own via game_player_equip fully overrides it (mapper intent wins). The three per-role cvars are unaffected by game_player_equip and always apply once roles are assigned.

---

## Spawning

| CVar | Default | Description |
| --- | --- | --- |
| **ttt_spawn_wave_interval** | 2 | Seconds between spawn waves at the start of a round, used only when a map has fewer spawn points than there are players to spawn. Has no effect when there are enough spawn points for everyone. |
| **ttt_use_weapon_spawn_scripts** | 1 | Enable processing of maps/[mapname]_ttt.txt for custom weapon and entity spawns defined per-map. |
| **ttt_weapon_spawn_count** | 0 | When a map has no TTT weapon spawn points, controls how many standard entity spawns are converted to weapon spawns. 0 = automatic: the game places maxPlayers + max(3, maxPlayers × 0.33) weapons. Set to a fixed number to override this formula. |
| **ttt_ignore_disabled_map_equipment** | 0 | Ignore the weapons, items and ammo a map turns off with its worldspawn disabled_equipment key, so only items.cfg and equipment.cfg decide what is sold, spawned and given. 0 = a map's list applies on top of those files. |
| **ttt_lua_weapons** | 0 | Load the Lua weapons of the mounted Workshop items at the next map. Turn single ones off, change their price or their settings in lua_weapons.cfg. See [Lua Weapons](lua_weapons.html). |
| **ttt_lua_map_scripts** | 1 | Run the Lua scripts that a map brings along in scripts/maps. 0 = maps play without them, from the next map on. See [Lua Weapons](lua_weapons.html). |
| **ttt_lua_dev** | 0 | For making Lua scripts: also load loose files in scripts/weapons and scripts/equipment, and load a file (also one in scripts/maps) again when it is saved. Only on a listen server with **sv_cheats** 1. |
| **ttt_map_settings** | 1 | Apply the settings a map ships in maps/<map>_settings.txt. A map can only set the settings listed in the [mapping guide](mapping.html), within their ranges. Its values win over server.cfg and the other configs, and each goes back at the end of the map. 0 = ignore the files. |
| **ttt_map_settings_ignore** | *(empty)* | Settings a map's settings file may never set, separated by spaces or commas, e.g. **ttt_traitor_pct sv_gravity**. The server's own value is kept and the map's line is written to the log. |
| **ttt_texture_mode** | 0 | Texture filtering on every player's game. 1 = off (sharp texels, for pixel art), 2 = on (smooth), 0 = each player's own **gl_texturemode**. Meant for a map's settings file, it changes the players' setting only while they are on the server. |
