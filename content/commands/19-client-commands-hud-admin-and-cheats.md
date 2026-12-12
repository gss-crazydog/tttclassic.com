# Client Commands: HUD, Admin & Cheats

## HUD & Interface

| Command | Default Key | Description |
| --- | --- | --- |
| **+showscores** / **+score** | Tab | Hold to display the scoreboard. |
| **togglescores** | - | Toggle the scoreboard open/closed. |
| **OpenPlayerTools** | - | Open Player Tools, for actions that were only a chat phrase or a console command (rock the vote, nominate a map). Also Player Tools in the pause menu. |
| **OpenPlayerList** | - | Open the player list, where you can mute players and call votes. Also on the pause menu. |
| **ttt_tutorial** | F1 | Open the tutorial dialog. |
| **ttt_lan_party_help** | F3 | Open the LAN Party Mode help dialog. Only works while ttt_lan_party_mode is on. |
| **ttt_lan_party_order** | F4 | Open the Traitor Equipment Order dialog, used to set a priority order for LAN Party Mode's auto-buy. Only works while ttt_lan_party_mode is on. |
| **ttt_version** | - | Print the current TTT Classic version, the contract version, and whether the map's bot navmesh is loaded. |
| **ttt_save_round_report** | - | Save the last round's events to ttt/logs/, like the round report's Save Log button. |
| **ttt_crosshair_code** | - | Print your crosshair's share code and copy it to the clipboard. |
| **ttt_crosshair_import** *<code>* | - | Set your crosshair from a TTT, CS2 or CS:GO share code. |
| **ttt_crosshair_adopt** | - | Take the crosshair of the player you are spectating in first person. |
| **find** | - | List the console commands and variables whose name or description has the search terms, with their values. Usage: find <terms>. With several terms, each one must match. Descriptions come from the game's docs/cvars.md (the same text as this guide), and server settings are listed even when the server is someone else's. Passwords show as (hidden). Type the name of one to see it. |
| **ttt_si_status** | - | Print whether Steam Input actions are in use: the connected controllers, whether their Steam configuration binds TTT Classic's actions, the active action set and the last used device. |
| **snapshot** | - | Take a screenshot. |

---

## Admin Commands

| Command | Description |
| --- | --- |
| **ttt_restartround** | Force the current round to restart. (admin or sv_cheats) |
| **ttt_print_roles** | Print every connected player's current role to console, with whether they are a bot, alive, their karma and their credits. (admin only) |
| **ttt_print_admins** | Print all currently connected admins and their Steam IDs. (admin only) |
| **ttt_print_adminreport** | Print the game event log for the current session. (admin only) |
| **ttt_print_damagelog** | Print the detailed damage log (admin only. Requires **ttt_log_damage_for_console** 1). |
| **ttt_gag** *<nick/#userid> [time] [flags]* | Gag a connected player. Flags: *a* = chat, *b* = voice (default is both). (admin only) |
| **ttt_addgag** *<authid> [time] [flags]* | Gag a player by SteamID, online or offline. Flags: *a* = chat, *b* = voice (default is both). (admin only) |
| **ttt_ungag** *<nick/#userid/authid>* | Remove a gag. (admin only) |
| **ttt_idle_reset** *<nick/#userid/authid>* | Clear a player's idle strikes, probation and spectator lock. Also in the scoreboard's right-click menu as "Clear idle strikes". (admin only) |
| **ttt_karma_unlock** *<nick/#userid/authid>* | End a player's low karma spectator time, with their karma reset. (admin only) |
| **ttt_kick** *<nick/#userid> [reason]* | Kick a connected player. (admin only) |
| **ttt_ban** *<nick/#userid> <minutes> [reason]* | Ban and kick a connected player. *0* minutes = permanent. (admin only) |
| **ttt_vote_cancel** | Cancel the running vote. (admin only) |
| **ttt_mapvote_force** | Start a map vote now. The map changes as soon as it ends. (admin only) |
| **ttt_vote_map** | Start a yes/no vote on changing to one map now. Usage: ttt_vote_map <map>. Also in TTT Server Tools. (admin only) |
| **ttt_teleport** *<nick/#userid> [x y z]* | Teleport a living player. Without coordinates, the player is brought to a clear spot next to you. Also in the scoreboard's right-click menu as "Teleport to Me". Works without sv_cheats. (admin only) |
| **ttt_slay** *<nick/#userid> [reason]* | Kill a living player, as if they had used kill. Everyone is told who did it. Also in the scoreboard's right-click menu as "Slay". (admin only) |
| **ttt_reveal_traitors** | Force the traitors to be revealed to the dead and spectators. (admin only) |
| **ttt_reveal_traitors_admins** | Privately reveal the traitors to spectating admins only, without notifying anyone else. (admin only) |

---

## Cheat Commands

*These require **sv_cheats** 1.*

| Command | Description |
| --- | --- |
| **ttt_force_innocent** | Set your own role to Innocent. |
| **ttt_force_traitor** | Set your own role to Traitor. |
| **ttt_force_detective** | Set your own role to Detective. |
| **ttt_cheat_credits** | Give yourself 10 equipment credits. |
| **ttt_give** *<nick/#userid/me/all/bots> <item>* | Give a living player, bot, yourself (me), every living player (all) or every living bot (bots) an item as if bought: a shop item's name (knife, radar, disguiser, lasersight), its class name, or any weapon_/item_/ammo_ class name. |
| **ttt_noclip** | Toggle noclip flight mode. |
| **ttt_godmode** | Toggle invincibility. |
| **getpos** | Print your position and view angles as a setpos ...;setang ... line you can paste back into the console (useful for map development). |
| **setpos *x y z*** | Teleport to a specific world coordinate. A spectator following someone is switched to free look there. |
| **setang *pitch yaw [roll]*** | Turn your view to these angles (pitch is positive looking down). |
| **setpos_player *nick/#userid x y z*** | Teleport another player to a specific world coordinate. |
| **savepos** | Save your current position, view angles, and crouch state for gotopos and gotopos_player. |
| **gotopos** | Teleport to your saved position. |
| **gotopos_player *nick/#userid*** | Teleport another player to your saved position. |
| **give *classname*** | Spawn and give yourself an item by entity classname, e.g. give weapon_deagle. |
| **fov *[value]*** | Get or set your field of view. Omit the value to print the current FOV. |
| **ent_fire *target [on/off/toggle/set] [value]*** | Use map entities by hand, as a map output would, with you as the activator. The target is a targetname (every entity with it), else a classname, or !picker (the entity under your crosshair). The use type defaults to toggle, and the value is for set. Mapper utility for testing triggers, buttons and traps. |
| **ttt_ent_info *[all]*** | Print the entity under your crosshair to the console: index, classname, targetname, target, model, origin, angles, bounds, spawnflags, health, solid/movetype, render settings and owner. On plain world geometry it prints the texture name and hit point instead. Triggers and other non-solid entities (and point entities like info_target) are only picked with ttt_ent_info all. |
| **ttt_ent_info_hud *[0/1/2]*** | Show the same information live in a panel beside the crosshair, updated as you look around. 2 also picks non-solid entities, like all above. Toggles without an argument. Turns off on a map change or when sv_cheats is turned off. |
| **ttt_debug_testhat** | Equip a deerstalker hat for testing. |
| **ttt_debug_triggers** *<0/1/2>* | Draw the map's trigger volumes in their real brush shapes, with their classname and targetname. 1 = trigger_* and ttt_trigger_*, 2 = every brush entity you can walk through (also func_illusionary, func_ladder, func_water, ...). A client cvar, read from the map file, so it also shows a trigger that is turned off. |
| **ttt_debug_clips** *<0/1>* | Draw the map's player clip brushes (CLIP texture): where a standing player collides with no visible wall. Read from the map file. A thin gap between clip and world brushes can show as clip. |

---

## Item Selection

*Standard engine commands for selecting items by classname rather than slot number.*

| Command | Description |
| --- | --- |
| **use *classname*** | Select and equip an item by entity classname (e.g. use weapon_crowbar). |
| **weapon_*classname*** | Shorthand for use weapon_classname. For example, weapon_crowbar selects the crowbar. |

![The ttt_ent_info_hud command's panel, aimed at a func_door_rotating.](images/commands/ent_info_hud.jpg)

![The trigger volumes of _ttt_warehouse with the cvar ttt_debug_triggers at 1.](images/commands/debug_triggers.jpg)

![The player clip brushes of _ttt_warehouse with the cvar ttt_debug_clips at 1.](images/commands/debug_clips.jpg)
