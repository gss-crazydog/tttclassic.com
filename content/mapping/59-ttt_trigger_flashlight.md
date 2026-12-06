# ttt_trigger_flashlight

A brush trigger that decides whether players inside can use the flashlight, whatever the rest of the map does. Use an Allow zone for a dark room on a map without flashlights, or a Block zone for a room where they shouldn't work. A light that is no longer allowed switches off when its player crosses the edge, and it stays off until they turn it on again.

Triggering it turns it on and off. A new round puts it back as it started. Where zones overlap, Block beats Allow. The flashlight's radius and color come from the smallest zone the player is standing in, by volume (width x depth x height), whatever order the zones were entered in. For nested zones that is the innermost one. A zone with no radius and no color set is not counted, so it never overrides one that has. The ttt_flashlight_override server cvar beats any zone.

| Property | Default | Description |
| --- | --- | --- |
| **Mode** (mode) | Allow | Whether players inside can use the flashlight. Options: Block, Allow. |
| **Radius** (radius) | 0 | The size of the flashlight's dynamic light inside an Allow zone. 0 keeps the map's radius. |
| **Flashlight Color (R G B)** (rendercolor) | 0 0 0 | The color of the flashlight's dynamic light inside an Allow zone. 0 0 0 keeps the map's color. |

**Spawnflags**:

| Value | Default | Description |
| --- | --- | --- |
| **1** (Start Off) | Off | The trigger starts off, until it is triggered. |
