# Server Commands

*These commands are run from the server console. The sv_cheats column indicates whether **sv_cheats** 1 must be enabled.*

| Command | sv_cheats | Description |
| --- | --- | --- |
| **ttt_version** | No | Print the current TTT Classic version, the contract version, and whether the map's bot navmesh is loaded. |
| **ttt_restartround** | Yes | Force the current round to end and restart. |
| **ttt_print_roles** | No | Print the current role of every connected player to the console, with whether they are a bot, alive, their karma and their credits. |
| **ttt_print_admins** | No | Print the Steam IDs and names of all currently connected admins. |
| **ttt_print_adminreport** | No | Print a log of significant game events (kills, role reveals, etc.) from the current map session. |
| **ttt_print_damagelog** | No | Print the detailed damage event log (requires **ttt_log_damage_for_console** 1). |
| **ttt_bot_add** | No | Add bots to the server. Usage: **ttt_bot_add** [count \| name]. With no argument it adds one bot with a made up name, with a number it adds that many, otherwise the text is the bot's name. It raises **ttt_bot_quota** by the bots added. Server console, or the console of an admin on the server. |
| **ttt_bot_kick** | No | Remove a bot. Usage: **ttt_bot_kick** <name \| #userid>. Part of a name is enough when only one bot matches it. Server console, or the console of an admin on the server. |
| **ttt_bot_kickall** | No | Remove every bot and set **ttt_bot_quota** to 0. Server console, or the console of an admin on the server. |
| **sv_setrole** | Yes | Force a player's role. Usage: **sv_setrole** [userid] [role]. Role names: innocent, traitor, detective. Server console only. Cannot be run from an admin player's client console. |
| **ttt_gag** | No | Gag a connected player. Usage: **ttt_gag** <nick/#userid> [time] [flags]. Flags: *a* = chat, *b* = voice (default is both). Also usable by admin players from their client console. |
| **ttt_addgag** | No | Gag a player by SteamID, online or offline. Usage: **ttt_addgag** <authid> [time] [flags]. Flags: *a* = chat, *b* = voice (default is both). Also usable by admin players from their client console. |
| **ttt_ungag** | No | Remove a gag. Usage: **ttt_ungag** <nick/#userid/authid>. Also usable by admin players from their client console. |
| **ttt_idle_reset** | No | Clear a player's idle strikes, probation and spectator lock. Usage: **ttt_idle_reset** <nick/#userid/authid> (works for players who left too). Also usable by admin players from their client console and the scoreboard's right-click menu. |
| **ttt_karma_unlock** | No | End a player's low karma spectator time (**ttt_karma_low_punishment** 3). Their karma is reset and they join the game again. Usage: **ttt_karma_unlock** <nick/#userid/authid> (works for players who left too). Also usable by admin players from their client console. |
| **ttt_kick** | No | Kick a connected player. Usage: **ttt_kick** <nick/#userid> [reason]. Also usable by admin players from their client console. |
| **ttt_ban** | No | Ban and kick a connected player. Usage: **ttt_ban** <nick/#userid> <minutes> [reason]. *0* minutes = permanent. Permanent bans are saved to banned.cfg, timed bans last until the server restarts. Remove a ban with **removeid** <authid>. Also usable by admin players from their client console. |
| **ttt_vote_cancel** | No | Cancel the running vote. Also usable by admin players from their client console. |
| **ttt_mapvote_force** | No | Start a map vote now. The map changes as soon as it ends. Also usable by admin players from their client console. |
| **ttt_vote_map** | No | Start a yes/no vote on changing to one map now. Usage: ttt_vote_map <map>. Also usable by admin players from their client console. |
| **ttt_teleport** | No | Teleport a living player to a world coordinate. Usage: **ttt_teleport** <nick/#userid> <x> <y> <z>. Admin players can also run it from their client console without coordinates to bring the player to a clear spot next to themselves. |
| **ttt_slay** | No | Kill a living player, as if they had used kill. Usage: **ttt_slay** <nick/#userid> [reason]. Everyone is told who did it. |
| **ttt_give** | Yes | Give a living player or bot an item, as if they had bought it. Usage: **ttt_give** <nick/#userid/me/all/bots> <item>. *all* gives it to every living player, *bots* to every living bot. The item is a shop item's name (knife, radar, disguiser, lasersight), its class name, or any weapon_/item_/ammo_ class name. |
| **ttt_reveal_traitors** | No | Reveal the traitors to the dead and spectators, as the reveal vote does. Also usable by admin players from their client console. |
| **ttt_reveal_traitors_admins** | No | Privately reveal the traitors to dead and spectating admins only, without notifying anyone else. Also usable by admin players from their client console. |
| **ttt_workshop_redownload** | No | Force the dedicated server to download every addon listed in ttt_workshop/addons.txt again now, regardless of whether Steam thinks an update is needed. The new files are put in place at the next map change. The server also checks these addons for updates by itself every few minutes and around every map change, so this is normally only needed to repair broken files. Server console only. Cannot be run from an admin player's client console. |
| **ttt_lua_check** | No | Check a Lua script in scripts/weapons, scripts/equipment or scripts/maps and list its mistakes, without loading it. Usage: **ttt_lua_check** <script>, the file name without .lua. Server console only. |
| **ttt_lua_reload** | Yes | Load every changed Lua script again now. Only on a listen server with **ttt_lua_dev** 1. |
