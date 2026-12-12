# env_state

A point entity that tracks a simple ON/OFF state. It's a simpler alternative to **multisource** when you just need one thing to gate another's Master field, and it can itself be locked by another master. Any entity that checks a Master (doors, buttons, etc.) treats an env_state as active exactly when it's in the ON state, so it works as a master with no other setup required.

| Property | Default | Description |
| --- | --- | --- |
| **Target** (target) | - | Fired on both ON and OFF transitions. |
| **Fire when turned on** (noise1) | - | Fired only when finishing a transition to ON. |
| **Fire when turned off** (noise2) | - | Fired only when finishing a transition to OFF. |
| **Master** (master) | - | Optional targetname of another master entity. While that master isn't triggered, this env_state ignores all Use input and cannot change state. |
| **Time to turn on** (turnontime) | 0 | Delay in seconds between being triggered ON and firing "Fire when turned on". If turned OFF again before this elapses, the ON outputs never fire and the transition is cancelled. |
| **Time to turn off** (turnofftime) | 0 | Delay in seconds between being triggered OFF and firing "Fire when turned off". If turned ON again before this elapses, the OFF outputs never fire and the transition is cancelled. |

**Spawnflags**:

| Value | Default | Description |
| --- | --- | --- |
| 1 | Off | Start On. The entity's initial state is ON instead of OFF. |

Unlike **multisource**, env_state responds correctly to USE_ON/USE_OFF inputs. Sending USE_ON to an already-ON env_state (or USE_OFF to an already-OFF one) is a no-op, rather than toggling.
