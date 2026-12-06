# momentary_rot_button

A directly-driven wheel/valve control (tracks the player's mouse movement while held, rather than firing on a single use like func_rot_button). Stock behavior is unchanged. TTT adds one new spawnflag on top of the stock set:

| Value | Default | Description |
| --- | --- | --- |
| **8388608** (Require Line of Sight) | Off | Requires the player to have a clear line of sight to +use this entity. Off by default, so this entity can normally be +used through walls or other blocking geometry. |
