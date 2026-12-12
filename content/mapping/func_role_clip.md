# func_role_clip

A brush entity that only players of some roles run into. Everyone else walks through it. Shots, grenades and objects always pass. Build it from CLIP brushes for an invisible wall, or from textured brushes (with a render mode, e.g. Additive) for a visible barrier like a force field.

Pick the roles the same way as on a **ttt_logic_role**: add a key with the role name (e.g. traitor, detective) and set it to 1. With no role key at all the listed role is traitor, as on **ttt_logic_role**. While the round prepares everyone counts as innocent, so a wall that lets only traitors through blocks everyone until the round starts.

| Property | Default | Description |
| --- | --- | --- |
| **Mode** (mode) | Block listed roles | Whether the listed roles are the ones blocked, or the only ones let through. |

**Mode** (mode) values:

| Value | Description |
| --- | --- |
| Block listed roles (default) | Players of the listed roles are blocked, everyone else walks through. |
| Only listed roles pass | Players of the listed roles walk through, everyone else is blocked. A traitor-only passage is traitor 1 with this mode. |

**Spawnflags**:

| Value | Default | Description |
| --- | --- | --- |
| 1 | Off | Start Off. Triggering it switches it on and off. |

Bots know about it: a bot of a blocked role goes round it, and the others walk through.
