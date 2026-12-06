# ttt_phase_timer

A point entity that reports the number of seconds left in a specific round phase (Preparation, Active Round, or Post-Round) when triggered. It's designed to target a stock **game_counter**: each time it fires, it sends the counter a "Set Value" (USE_SET) signal with the current seconds remaining, which updates the counter's value. This lets you trigger something at an exact seconds-remaining mark.

| Property | Default | Description |
| --- | --- | --- |
| **Target** (target) | - | The **game_counter** (or any other entity that reacts to USE_SET) to notify. |
| **Phase** (phase) | Active Round | The round phase this timer counts down (Preparation, Active Round, or Post-Round). The entity only fires while that phase is currently active. If triggered (or ticking via Auto Fire) during any other phase, it does nothing. |

**Spawnflags**:

| Value | Default | Description |
| --- | --- | --- |
| **1** (Auto Fire, every second) | Off | If set, the entity automatically fires at its target once per second for the lifetime of the map, in addition to firing whenever it's externally triggered. Needed for the **game_counter** pairing below to track the clock live rather than only updating on manual triggers. |

**Example:** To trigger a trap exactly 30 seconds before the active round ends:

1. Create a **game_counter** with Limit Value set to 30.
2. Set the **game_counter**'s target to whatever you want to trigger.
3. Create a **ttt_phase_timer**, set its target to the **game_counter**, its phase to Active Round, and check Auto Fire.
