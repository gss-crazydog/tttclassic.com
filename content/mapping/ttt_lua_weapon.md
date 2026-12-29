# ttt_lua_weapon

Places a [Lua weapon](lua_weapons.html), which the server has from a Workshop item.

| Property | Default | Description |
| --- | --- | --- |
| **Weapon** (weapon) | - | The weapon_name of the script, e.g. **weapon_example_carbine**, or a pickup of its own ammo, e.g. **ammo_power_cell**. |
| **Fallback** (fallback) | - | A built-in weapon or ammo to place when the server does not have the Lua weapon, e.g. **weapon_m16**. Empty places nothing. |

**Spawnflags**:

| Value | Default | Description |
| --- | --- | --- |
| **1** | Off | Start Disabled: the spawner starts disabled and won't spawn its item until enabled. |
| **256** | Off | Absolute Position: spawns the item exactly at its placed origin/angles instead of falling and settling flat on the floor beneath it. |
