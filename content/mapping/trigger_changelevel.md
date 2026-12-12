# trigger_changelevel

The stock level change trigger. In stock Half-Life it is switched off in multiplayer. In TTT it works: when a player touches it, or when it is triggered (a button, a relay, a trigger), the map ends and the server changes to the map in its **map** key. It ends the map the way the map vote does. The round is cut short, players see the end of map intermission, then everyone is moved to the new map by the server as usual. Use it for a hub map with buttons that lead to other maps, or an exit at the end of a map.

| Property | Default | Description |
| --- | --- | --- |
| **New map name** (map) | - | The map to change to, without the .bsp (for example **ttt_rooftops**). If the map does not exist on the server, nothing happens. It can be the current map, which reloads it. |
| **Name** (targetname) | - | Needed to trigger it from a button or another entity. A named trigger still changes the level when a player touches it, unless USE Only is set. |
| **Spawnflag 2** (USE Only) | Off | Touching does nothing, it only changes the level when triggered. Use this with a button. |

Notes:

- No landmark is needed. The **landmark**, **changetarget** and **changedelay** keys and the No Intermission flag are only used by single player transitions and are ignored in multiplayer.
- Its Target is fired when the level change starts, with the player as the activator.
- A dead player or a spectator touching it does nothing. Once the map is already ending, a second trigger is ignored.
- The server's map vote, if it has already chosen a next map, is replaced by this trigger's map. An end of map intermission always runs and does not wait for a key press.
