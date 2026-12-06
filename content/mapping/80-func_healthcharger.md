# func_healthcharger

A wall-mounted health recharger. Stock Half-Life gives this entity no configurable recharge behavior at all. TTT adds real controls for both:

| Property | Default | Description |
| --- | --- | --- |
| **Recharge Time** (recharge_time) | 60 | Time in seconds for the charger to recharge once depleted. 0 or less disables automatic recharging. |
| **Charge Amount** (charge_amount) | 50 | Total health the charger can dispense before it depletes and needs to recharge. |

**Spawnflags**: One new flag alongside the stock set:

| Value | Default | Description |
| --- | --- | --- |
| **8388608** (Require Line of Sight) | Off | Requires the player to have a clear line of sight to +use this entity. Off by default, so this entity can normally be +used through walls or other blocking geometry. |
