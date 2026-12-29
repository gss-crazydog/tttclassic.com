# func_breakable

A standard brush breakable. TTT replaces the stock Spawn On Break dropdown's contents with the full TTT weapon/ammo roster instead of stock Half-Life items (this same swapped list is shared by every other Breakable-derived entity, such as **func_pushable**), and adds three new spawnflags on top of the stock set.

During waiting for players, every Breakable-derived entity comes back 30 seconds after it was broken or removed, with Repaired When Triggered or not, and also after **trigger_remove** or a killtarget. It waits while a player or an object is where it would be.

**Spawnflags**:

| Value | Default | Description |
| --- | --- | --- |
| 8 | Off | C4 Only. Only a **C4** or **suicide bomb** explosion can damage this breakable. Bullets, melee, grenades, rockets, and any other damage source are ignored entirely. Either explosion always destroys it outright, ignoring blast falloff. |
| 512 | Off | Unbreakable during prep. The breakable takes no damage, cannot be broken by touch or pressure, and cannot be set on fire during the preparation phase. Map logic can still break it. |
| 1024 | Off | Repaired When Triggered. Triggering it rebuilds it once broken, instead of breaking it. A player or an object where it would be keeps it broken until the next trigger. Triggering it while whole does nothing. |

## Breakables in Doors

A **func_breakable** whose **Parent Entity** (parent) is a **func_door** or **func_door_rotating** is a part of that door. It moves and turns with it, stays solid, opens it when touched, and can be broken with the door shut, open or moving.

- **Window in a door**: build the door with a hole, fill the hole with the breakable and set its **Parent Entity** to the door's name. When several doors share the name (double doors), it belongs to the one it is built in.
- **Origin Brush**: on a **func_door_rotating** the breakable needs an Origin Brush at the same point as the door's. On a **func_door** it needs none.
- **Door that opens on touch**: the door needs a name for this, and a named door opens only when triggered. Set its **Opens On Touch When Named** flag (8192) to have it open on touch as well.
- **Breakable door**: build the breakable around the whole door, so it is what players see and hit, and also set its **KillTarget** (killtarget) to the door. Breaking it removes the door until the next round.
- A breakable still whole breaks when its door is removed.
