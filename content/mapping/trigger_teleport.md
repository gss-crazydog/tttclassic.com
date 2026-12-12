# trigger_teleport

A stock brush trigger that teleports the toucher to an **info_teleport_destination**. Stock **trigger_teleport** has no keyvalues at all beyond a bare Target field. TTT extends it to support multiple possible destinations and configurable pick order.

| Property | Default | Description |
| --- | --- | --- |
| **Target** (target) | - | The targetname of the destination entity to teleport to. |
| **Destination Order** (teleport_mode) | Sequential | Controls how a destination is picked from the pool each time this trigger is used. See values below. |

**Multiple destinations:** Add extra keys where the value is another destination's targetname. The key name just needs to be unique in the property grid (e.g. target#1, target#2, ...).

**Destination pooling:** Multiple **info_teleport_destination** entities may share the same targetname. Every entity matching any of the trigger's target keys is combined into one pool to pick from.

**Destination Order** (teleport_mode) values:

| Value | Description |
| --- | --- |
| **0** (default) | Sequential. Cycles through the pool in the order the destinations were defined/found. |
| **1** | Shuffled Sequential. Shuffles the pool's order at the start of each round (and again once every destination in the current shuffle has been used), then cycles through that shuffled order sequentially. |
| **2** | Random. Picks randomly from the pool on every use, never repeating the immediately-previous pick. |

**Spawnflags**:

| Value | Default | Description |
| --- | --- | --- |
| **1** | Off | Monsters. Allow monsters to use this teleporter. |
| **2** | Off | No Clients. Prevent players from using this teleporter. |
| **4** | Off | Pushables. |

To teleport the player who pressed a button rather than whoever touches a brush, use **point_teleport** (see its section earlier in this guide). It takes the same destination keys.

A teleported player carrying something with the Magneto Wrench takes it along. To keep objects from being carried through, put a **ttt_force_drop** trigger in front of the teleporter (see its section earlier in this guide).
