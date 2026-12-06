# ttt_damageowner

Used to specify that a player is responsible for the damage and kills made by another entity, like a **trigger_hurt**. Trigger this entity with a trigger_relay. The On input sets the activating player as the owner, and the Off input clears the owner.

| Property | Default | Description |
| --- | --- | --- |
| **Damager** (damager) | - | The name of the entity that will be dealing damage (e.g., the targetname of a **trigger_hurt**). A **func_water** with lava or slime content also works. Lava and slime that are plain world brushes can't be owned, since they have no targetname. |
| **Killfeed Name** (killname) | - | The name used in the round report for the damage source. For example, if set to "the gas trap", the event log will read "'Player 1' was killed by 'Player 2' using 'the gas trap'." This name takes effect the first time the entity is activated. |
| **Avoidable Damage** (avoidable) | No | If Yes, the owner still gets credit for the damage and kills (points, round report), but damaging or killing teammates with this entity will not reduce their karma or break a clean round. Use this for hazards a victim could reasonably have avoided. |

**Inputs**:

| Input | Description |
| --- | --- |
| **On** | Makes the activator of this input the damage owner for the target entity, meaning the damage the entity deals is attributed to that player (for points, karma, round report). |
| **Off** | Clears out the damage owner for the target entity. |
