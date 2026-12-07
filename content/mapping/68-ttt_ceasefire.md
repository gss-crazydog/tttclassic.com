# ttt_ceasefire

A point entity that stops all damage to players while it is on: weapons, grenades, C4, falls, **trigger_hurt**, drowning. Hits give no knockback either. Healing still works, and a player can still use the `kill` command.

Triggering it turns it on and off (On and Off signals set it), and a new round puts it back as it started. With several on, any one of them is enough. Show players that it is on yourself, for example with a **ttt_game_text** fired by the same trigger.

It has no keyvalues of its own besides its name.

**Spawnflags**:

| Value | Default | Description |
| --- | --- | --- |
| **1** (Start On) | Off | It starts on, until it is triggered. |
| **2** (Player Damage Only) | Off | Only damage caused by a player is stopped, including a trap credited to a player with a **ttt_damageowner**. Falls, **trigger_hurt** and drowning still hurt, so a kill pit keeps working. |

**Example**, a button that stops the fighting for 30 seconds:

1. Make a **ttt_ceasefire** named ceasefire.
2. Make a **multi_manager** named ceasefire_mm that fires ceasefire at 0 and again at 30.
3. Give a **func_button** the Target ceasefire_mm.
