# ttt_bot_nav_link

A way across for bots where the generated navmesh has none: from this entity to the entity named in its Target (another **ttt_bot_nav_link** or an **info_target**). Use it for a beam or plank too thin for the mesh, a jump the generator did not find, or a drop. Place both ends on the floor, within 64 units of where bots walk. Bots take the link when the way round is missing or much longer.

| Property | Default | Description |
| --- | --- | --- |
| **Target** (target) | - | The far end of the link. |
| **Kind** (kind) | Walk | How bots get across. |

**Kind** (kind) values:

| Value | Description |
| --- | --- |
| Walk (default) | Walked along its line, slowly, like a plank. |
| Jump | A jump from this end to the far one. |
| Drop | A fall from this end to the far one. One a bot would be hurt by is only taken when it has no other way. |

**Spawnflags**:

| Value | Default | Description |
| --- | --- | --- |
| 1 | Off | Two Way. Bots may take it back the other way too. A jump back is a drop and a drop back is a jump. |
