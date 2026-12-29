# ttt_script

A point entity that runs a function of a Lua script each time it is triggered. Use it for puzzles, traps and other logic that would take many entities. The script is a file in scripts/maps/ that you ship with the map. How to write one, with an example, is under "Map Scripts" in the [Lua guide](lua_weapons.html).

| Property | Default | Description |
| --- | --- | --- |
| **Script** (script) | - | The name of the file, without the folder and .lua. **example_vault** runs scripts/maps/example_vault.lua. |
| **Function** (function) | main | The function to run, from the functions table of the script. |
| **Angles** (angles) | 0 0 0 | The way shots and thrown things of the script fly when it gives no direction. |

Several **ttt_script** entities can run functions of the same script, and they share its variables. The function is told what triggered it and how (Toggle, On or Off). The script also hears of game events, such as the start of a round, without being triggered.
