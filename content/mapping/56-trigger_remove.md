# trigger_remove

A trigger entity that instantly removes specific entities that touch it. This is useful for cleaning up areas or preventing item accumulation in specific zones.

**Entities Removed:**

| Category | Entities |
| --- | --- |
| **Corpses** | Dead player bodies (**ttt_corpse**). |
| **Weapon Bundles** | Dropped weapons and ammo boxes (**weaponbox**). |
| **Loose Weapons** | Any entity starting with weapon_ (e.g., **weapon_m16**, **weapon_knife**). |
| **Loose Ammo/Items** | Any entity starting with item_ or ammo_ (e.g., **ammo_9mm**). |

**Note**:
This trigger **does not** remove living players. Removal is instant upon touch.

**Breaking pushables**: With the Pushables flag it breaks the **func_pushable**s that reach it instead, into gibs of their material, even ones that are not breakable, and leaves corpses, weapons and ammo alone. A broken one is back at the next round, or after 30 seconds during waiting for players. One being carried with the Magneto Wrench is dropped first. A **prop_physics** that reaches it is taken away until the next round.

| Property | Default | Description |
| --- | --- | --- |
| **Pushable Name Filter** (activator_name) | - | Only with the Pushables flag. Only **func_pushable**s and **prop_physics** whose name matches are taken. Not case sensitive. End with * to match every name starting with the text before it (crate*). |

**Spawnflags**:

| Value | Default | Description |
| --- | --- | --- |
| 4 | Off | Pushables (break them). Breaks func_pushables and takes prop_physics away until the next round, instead of removing corpses, weapons and ammo. |
| 16 | Off | Start Off. A named trigger_remove is switched on and off when triggered. |
