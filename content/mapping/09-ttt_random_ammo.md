# ttt_random_ammo

Spawns one or more random ammo boxes, all of the same type.

| Property | Default | Description |
| --- | --- | --- |
| **Ammo Count** (count) | 1 | The number of ammo boxes to spawn. |

**Spawnflags**:

| Value | Default | Description |
| --- | --- | --- |
| **1** (Start Disabled) | Off | The spawner starts disabled. |

> **Note:** To prevent ammo boxes from piling up in one spot, a spawn from **ttt_random_weapon**'s extra ammo or from **ttt_random_ammo** is skipped if 100 or more previously spawned ammo boxes are already visible from that location. Ammo placed directly via its own ammo_* classname is not subject to this check.
