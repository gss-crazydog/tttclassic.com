# func_player_clip

A brush entity that only players run into, whatever their role. Shots, grenades, objects (**func_pushable**s, corpses, dropped weapons), spectator chickens and spectators all pass. Build it from CLIP brushes for an invisible wall, or from textured brushes (with a render mode, e.g. Additive) for a visible barrier like a force field. To block only some roles, use **func_role_clip**, and to block only objects, **func_object_clip**.

Only player movement runs into it. A moving platform, a door or a teleport can still put a player inside it, and a player inside it is stuck, so keep those away from it, and don't switch it on where someone may be standing.

**Spawnflags**:

| Value | Default | Description |
| --- | --- | --- |
| 1 | Off | Start Off. Triggering it switches it on and off. |

Bots know about it and go round it.
