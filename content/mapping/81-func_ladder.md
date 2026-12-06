# func_ladder

Makes a brush area vertically negotiable, letting players climb it like a ladder. Stock Half-Life gives this entity no keyvalues at all. TTT adds an optional per-ladder sound override:

| Property | Default | Description |
| --- | --- | --- |
| **Sound Group** (sound_group) | 0 | If set to a value greater than 0, this ladder plays the climbing sound(s) defined by the **ttt_ladder_sound_group** entity with the matching Group value, instead of the map-wide default (or a **ttt_footstep_override** Ladder override, if one is placed). 0 means no per-ladder override. See the ttt_ladder_sound_group section for details. |
