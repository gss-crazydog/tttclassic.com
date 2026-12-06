# game_zone_player

A brush entity that counts players inside/outside its volume when triggered, firing targets or reporting counts. Stock **game_zone_player** only tracks in/out targets and counts. TTT adds server-wide and status-based counters, plus a dynamic role-filtering system:

| Property | Default | Description |
| --- | --- | --- |
| **Target for IN players** (intarget) | - | Target to fire for each living player inside the zone. |
| **Target for OUT players** (outtarget) | - | Target to fire for each living player outside the zone. |
| **Counter for IN players** (incount) | - | Target (e.g. a **game_counter**) to notify with the number of living players inside the zone (fires USE_SET). Dead players and spectators are neither in nor out. |
| **Counter for OUT players** (outcount) | - | Target to notify with the number of living players outside the zone. |
| **Counter for living players** (totalcount) | - | Target to notify with the number of living players on the server (in plus out). |
| **Counter for players who are Missing in Action** (miacount) | - | Target to notify with the number of players who are Missing in Action. |
| **Counter for players who are Confirmed Dead** (confirmeddeadcount) | - | Target to notify with the number of players who are Confirmed Dead. |

**Role-specific counting**: You can count specific roles inside or outside the zone by adding custom keys named in the format <rolename>incount and <rolename>outcount (e.g. traitorincount, detectiveoutcount) set to the target destination to receive the count. These aren't SmartEdit-visible fields. Add them by hand.

**Inverse role-specific counting**: Prefix a role-specific key with not (e.g. nottraitorincount, notdetectiveoutcount) to count players who do *not* have that role instead.

**Spawnflags**:

| Value | Default | Description |
| --- | --- | --- |
| 1 | Off | Count Objects. The In Count also counts the objects in the zone (func_pushables, prop_physics, corpses and dropped weapons), all but the activator. With a **game_counter** (Limit Value 0, Comparison Less Or Equal) as the In Count, a slot that a dropped box fills can check it is otherwise empty before the box is used up. |
