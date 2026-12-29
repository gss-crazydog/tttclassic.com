# game_player_equip

A stock point entity that gives a fixed set of weapons/items to a player. By default it fires automatically for every player as they spawn each round; add custom keys named after the item classname (e.g. weapon_9mmhandgun, ammo_9mmclip) with the count to give as the value.

Passive items work too, such as ttt_armor or ttt_radar.

**Spawnflags**:

| Value | Default | Description |
| --- | --- | --- |
| **1** (Use Only) | Off | Only gives items when triggered (USE), instead of automatically every time a player spawns. |
| **2** (Drop To Ground) | Off | If an item can't actually be given (e.g. the player already has that weapon, or is already at max ammo for it), let it fall and settle on the ground instead of leaving it pinned in place, floating, at the player's position. |
