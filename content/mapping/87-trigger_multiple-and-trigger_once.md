# trigger_multiple and trigger_once

The stock touch triggers. With the Pushables spawnflag a **func_pushable** or **prop_physics** fires them too, and with the new Corpses spawnflag (8) a corpse. An object carried with the Magneto Wrench fires them while it is carried into the trigger, and so does one dropped into it. With the Items spawnflag (64) a dropped weapon or ammo does, but not one a player holds. TTT adds a filter for which object that is, a way to use the object up, and Source style touch outputs.

| Property | Default | Description |
| --- | --- | --- |
| **Activator Name Filter** (activator_name) | - | If set, only an activator whose name matches fires the trigger, so with the Pushables flag only that **func_pushable** or **prop_physics**. Not case sensitive. End with * to match every name starting with the text before it (box_*). Players have no name, so they never match. |
| **Kill target** (killtarget) | - | Removes the entities with this name when the trigger fires. **!activator** removes the object that fired it (never a player). A map entity removed this way comes back at the next round. The same works on every entity with a Kill target, like **trigger_relay**. |
| **On Start Touch** (OnStartTouch) | - | Fired for each player or object that comes in, with it as the activator. Setting any of the three touch keys makes the trigger fire them in place of Target, and the Delay before reset no longer applies. |
| **On End Touch** (OnEndTouch) | - | Fired for each player or object that leaves (or dies, or is removed), with it as the activator. One that has not touched the trigger for a quarter of a second has left. |
| **On End Touch All** (OnEndTouchAll) | - | Fired when the last player or object inside leaves, with it as the activator. |

**Example**, a door that stays open while anyone stands on its plate: a **trigger_multiple** on the plate with On Start Touch a **trigger_relay** that uses the door on (Trigger State On) and On End Touch All one that uses it off. A **func_door** used on only opens and used off only closes, so a second player stepping on does nothing.

**Example**, a chute that takes three boxes:

1. Make the boxes **func_pushable**s with an Origin Brush, named box_1, box_2 and box_3.
2. Make a **trigger_multiple** in the chute with the Pushables and No Clients spawnflags, Activator Name Filter box_*, Kill target !activator and Target a **game_counter**.
3. Give the **game_counter** a Limit Value of 3 and a Target for what happens once all three are in.
