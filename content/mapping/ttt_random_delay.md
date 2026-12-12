# ttt_random_delay

A point entity that fires its target after a random delay when triggered. The delay is re-rolled between **Min Time** and **Max Time** every time it's triggered. Triggering it with a **Set State** input of **Off** cancels a pending fire (including an in-progress Cyclic loop) without disabling the entity. It can still be triggered again afterward.

| Property | Default | Description |
| --- | --- | --- |
| **Target** (target) | - | The entity to fire after the delay. |
| **Min Time** (mintime) | 0 | The minimum delay, in seconds, before the target is fired. |
| **Max Time** (maxtime) | 0 | The maximum delay, in seconds, before the target is fired. |

**Spawnflags**:

| Value | Default | Description |
| --- | --- | --- |
| **1** (Fire Once) | Off | The entity will fire one time and then disable itself. Takes priority over Cyclic if both are set. |
| **2** (Cyclic, Repeat Automatically) | Off | After firing, the entity automatically re-arms itself with a freshly rolled delay and keeps looping indefinitely, without needing to be triggered again. Trigger it once to start the loop. Trigger it with Off to stop. |

**Example:** To make an entity named **foobar** fire between 30 and 90 seconds after being triggered:

```
"target" "foobar"
"targetname" "foobar_random"
"mintime" "30.0"
"maxtime" "90.0"
```

**Cyclic Example:** To make an entity named **foobar** fire repeatedly, forever, on a random 30-90 second cadence once the round starts, target this entity with a **trigger_auto** and set spawnflag **2** (Cyclic):

```
"classname" "trigger_auto"
"target" "foobar_random"

"classname" "ttt_random_delay"
"targetname" "foobar_random"
"target" "foobar"
"mintime" "30.0"
"maxtime" "90.0"
"spawnflags" "2"
```
