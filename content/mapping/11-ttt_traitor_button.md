# ttt_traitor_button

An invisible button that can only be activated by Traitors, from a distance, via their HUD. If parented to another entity, this entity must have a targetname set.

| Property | Default | Description |
| --- | --- | --- |
| **Target** (target) | - | The entity to trigger when the button is used. |
| **Delay Before Reset** (delay) | 1.0 | Time in seconds before the button can be used again. A negative value makes it a one-time use button. After being pressed once, it locks permanently. A positive value below 1 is silently clamped up to 1 second minimum. |
| **Description** (description) | Activate | Text shown on a Traitor's HUD when looking at the button. |
| **Usable Range** (usable_range) | 1024 | Maximum distance in Hammer units a Traitor can be to use the button. |

**Spawnflags**:

| Value | Default | Description |
| --- | --- | --- |
| **1** (Require Line of Sight) | Off | Button can only be activated when the Traitor has an unobstructed line of sight to it. Without this flag, the button can be activated through walls. |
| **2** (Global) | Off | Button can be activated from anywhere on the map, by its description in the Traps tab of the Traitor's equipment menu. A global button has no marker in the world, and Usable Range and Require Line of Sight no longer apply to it. |
| **1024** (Start Locked) | Off | Button begins in a locked state and must be unlocked via ttt_traitor_button_locker before it can be used. |
