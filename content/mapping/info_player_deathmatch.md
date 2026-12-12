# info_player_deathmatch

The standard player spawn point entity. TTT requires at least one of these in every map. See General Requirements earlier in this guide. TTT adds a spawnflag and entity-parenting/targeting support on top of the stock spawn:

| Property | Default | Description |
| --- | --- | --- |
| **Target** (target) | - | Target to fire. |
| **Master** (master) | - | Master. |

**Spawnflags**:

| Value | Default | Description |
| --- | --- | --- |
| **1** (Start Disabled) | Off | The spawn point starts disabled and won't be used until it's enabled via triggers. Useful for staging spawns that only become available under certain map conditions. |

Like every named entity, **info_player_deathmatch** also supports the generic parent field described in the Entity Parenting section.
