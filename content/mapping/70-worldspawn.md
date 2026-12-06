# worldspawn

**Worldspawn** is a built-in entity that contains global map settings. Every map has exactly one, created automatically. Alongside the stock keyvalues (message, skyname, sounds, light, and so on), TTT adds a set of properties and outputs that make worldspawn the central hub for map-level voice range and round-event hooks:

| Property | Default | Description |
| --- | --- | --- |
| **Max Voice/Chat distance** (MaxVoiceRange) | - | The number of Hammer units that two players must be within to be able to hear each other or view each other's text chat. Note that servers can override this setting. |
| **Max Voice/Chat wall thickness** (MaxVoiceWallRange) | - | The maximum combined thickness of walls that voice or text chat can travel through. Two players separated by this much continuous or disjoint brush thickness cannot hear each other or see each other's text chat. Note that servers can override this setting. |
| **Texture filtering** (texturemode) | Player setting | Texture filtering on every player's game while they play this map. **Off** (1) draws the textures with no filtering, so pixel art textures stay crisp instead of being blurred. **On** (2) forces smooth filtering. Each player's own **gl_texturemode** comes back when the map ends or they leave the server. |
| **No round timer** (noroundtimer) | No | The active round has no time limit and only ends when a side wins, by kills or a **ttt_win**. Preparation and post-round time still count down. The HUD shows no timer during the round, and haste mode, **Time Ran Out Target**, **Overtime Target** and an Active Round **ttt_phase_timer** do nothing on this map. |
| **Disabled equipment** (disabled_equipment) | - | A space separated list of classnames this map turns off, for example **weapon_c4 weapon_disc ttt_radar ammo_762**. Weapons, passive items (**ttt_armor**, **ttt_disguiser**, **ttt_radar**, **ttt_lasersight**) and ammo can be listed. A listed item is not sold in any shop, not spawned by a placed weapon_*/ammo_* entity, **ttt_random_weapon** or **ttt_random_ammo**, not given by starting equipment or **game_player_equip**, and cannot be picked up. A placed weapon or ammo entity of a disabled item spawns a random weapon or ammo box instead. Ammo is not turned off with its weapon, list the **ammo_** classname too. This only turns items off on top of the server's own items.cfg and equipment.cfg, and a server can ignore the list with **ttt_ignore_disabled_map_equipment**. |
| **Author SteamID** (author_steamid) | - | The SteamID of the map creator. This is used to highlight the creator's name in the scoreboard with a special color. For example, STEAM_0:0:11101. Multiple IDs can be provided, separated by commas. |
| **Recommended min players** (recommended_min_players) | - | The fewest players the map plays well with. The Create Server dialog shows the recommended player count on each map's picture and next to the selected map, in red when the Max players setting is outside it. A server's map vote also picks maps for the ballot whose recommendation the players fit first, unless the server sets its own limits. Set either one alone for an open range. |
| **Recommended max players** (recommended_max_players) | - | The most players the map plays well with. For a map you cannot recompile, both can also be set in a **modify** block for worldspawn in the map's entity file (**maps/<map>_ttt.vdf**). |
| **Map Description / Title** (message) | - | The title of the map. This is also displayed in Rich Presence. |

**Outputs**:

| Output | Description |
| --- | --- |
| **Prep Time Target** (RoundPreparation) | Fires when the Preparation phase of a round starts, before weapons/ammo spawn and before players respawn. Use this instead of **trigger_auto** for anything that needs to happen right at round start, such as enabling/disabling a placed weapon or ammo entity, a **ttt_random_weapon**/**ttt_random_ammo**, or an **info_player_deathmatch** spawnpoint. **trigger_auto** fires too late for these (see the Stock Half-Life Entities section). If you need to reach several differently-named targets, either give them all the same targetname so a single target fires them all, or point this at a **multi_manager** that fans out to each one. |
| **Round Start Target** (RoundStart) | Fires when a round begins, meaning traitors have been selected. |
| **Traitors Win Target** (TraitorWin) | Fires when a round ends and traitors won. |
| **Innocent Win Target** (InnocentWin) | Fires when a round ends and innocents won. |
| **Time Ran Out Target** (TimeRanOut) | Fires when a round ends because time ran out. |
| **Round Player Count Target** (RoundPlayerCount) | Set to a **game_counter** to react to the number of players who will be in the round. |
| **Overtime Target** (Overtime) | Fires once when the round enters overtime, meaning haste mode has extended the round past its normal end time. |
