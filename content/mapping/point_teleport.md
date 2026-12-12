# point_teleport

A point entity that teleports whoever activated it. Point a **func_button** at it and the player who pressed the button is teleported. The activator is passed along through a **multi_manager**, **trigger_relay** or **ttt_random_delay** in between, so it also works at the end of a chain.

With no **Destination**, the activator is teleported to this entity's own position, facing its own angles. Place it with its bottom on the floor, like an **info_teleport_destination**. With a Destination, it picks from a pool exactly like **trigger_teleport** (see that section later in this guide): extra keys whose value is another destination's targetname (target#1, target#2, ...), and every entity that shares a matching targetname.

The activator lands with no velocity. Like with **trigger_teleport**, the destination is not checked for anyone already standing there.

| Property | Default | Description |
| --- | --- | --- |
| **Destination** (target) | - | Optional. The targetname of the info_teleport_destination (or other entity) to teleport to. Leave empty to use this entity's own position and angles. |
| **Destination Order** (teleport_mode) | Sequential | Controls how a destination is picked from the pool each time this entity is triggered. Same values as trigger_teleport's. |
| **Entity to move** (entity) | - | Optional. Moves this entity instead of the activator: every entity with this name, or !activator for the activator whatever it is. It may be an object, like a **func_pushable** with an Origin Brush, whose origin is put on the destination. An object someone carries with the Magneto Wrench is taken off the wrench and moved on its own (see Don't move if carried). |
| **Master** (master) | - | Optional. While this master isn't triggered, this entity does nothing. |
| **On Teleport** (OnTeleport) | - | Target to fire, with the same activator, after the activator (or the Entity to move) was teleported. |
| **On Fail** (OnFail) | - | Target to fire if nobody was teleported: the activator was not a living player or monster (or nothing matched Entity to move), or no destination was found. |

**Spawnflags**:

| Flag | Name | Description |
| --- | --- | --- |
| **1** | Don't move if carried | An Entity to move that someone carries with the Magneto Wrench is not moved by this entity: it stays attached to the wrench and goes wherever its carrier goes. Without it, it is taken off the wrench and moved on its own. Use it on a portal that moves dropped objects, so one carried through with its carrier is not moved twice. |

An object it moves (not a player or monster) arrives with no velocity.

**Destination Order** (teleport_mode) values:

| Value | Description |
| --- | --- |
| **0** (default) | Sequential. Cycles through the pool in the order the destinations were defined/found. |
| **1** | Shuffled Sequential. Shuffles the pool's order at the start of each round (and again once every destination in the current shuffle has been used), then cycles through that shuffled order sequentially. |
| **2** | Random. Picks randomly from the pool on every use, never repeating the immediately-previous pick. |

**Moving objects:** A **func_pushable** goes back to where it started at the next round. That makes Entity to move a way to "spawn" an object during a round: keep it in a sealed room players cannot reach and move it out when it should appear. To place an object somewhere random each round, give a **ttt_random** one **point_teleport** per spot and fire it from worldspawn's Round Start Target (see the worldspawn section later in this guide).

**Example:** A button that sends the player who presses it to the roof:

```
"classname" "func_button"
"target" "roof_tp"

"classname" "point_teleport"
"targetname" "roof_tp"
"angles" "0 90 0"
```
