# game_counter

A stock point entity that counts events and fires its target once the count hits a limit. TTT extends it with a comparison mode, since the default behavior only fires on an exact match between the current count and the Limit Value. If the count skips past the limit (e.g. a USE_SET from **game_zone_player** or **ttt_phase_timer** jumps straight to a value beyond it), it would otherwise never fire.

| Property | Default | Description |
| --- | --- | --- |
| **Comparison** (comparison) | Equal | How the count is compared against the Limit Value. Equal only fires on an exact match. Greater Or Equal / Less Or Equal fire once the count has reached or passed the limit in that direction, and will keep firing on every subsequent count change unless "Disable On fire" is also set. |

***game_counter**'s spawnflag bit 1 is labeled "Disable On fire" here (stock calls the same bit "Remove On fire"). See the category overview for the full list of entities that got this label change.*
