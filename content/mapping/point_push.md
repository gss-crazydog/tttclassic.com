# point_push

A point entity that pushes players and objects away from itself without damage, like a **trigger_push** that radiates out from a point. Carried objects and brushes are not pushed. Name it as a **ttt_damageowner**'s Damager to credit a death from the push (a fall, a trap) to that player.

| Property | Default | Description |
| --- | --- | --- |
| **Radius** (radius) | 128 | How far from the point it reaches. |
| **Speed** (speed) | 300 | How fast it pushes, in units per second, straight away from the point. Something on the ground is lifted a little so the floor does not stop the push. |

**Spawnflags**:

| Value | Default | Description |
| --- | --- | --- |
| 1 | Off | Once Only. Each trigger gives one push, a blast. Otherwise it pushes while it is on, and triggering it switches it. |
| 2 | Off | Start Off. Without Once Only, it waits for a trigger to start pushing. |
| 4 | Off | Activator Only. Only whoever triggered it is pushed, and only while they are within the radius. Without Once Only, it keeps pushing the last one to trigger it while it is on. |
