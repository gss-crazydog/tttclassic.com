# func_button

A standard brush button. TTT adds custom sound overrides on top of the stock button keyvalues (Speed, Health, Lip, Sounds, Locked/Unlocked Sound & Sentence, and so on):

| Property | Default | Description |
| --- | --- | --- |
| **Custom Sound** (custom_sound) | - | Filepath to a custom .wav sound to play when pressed. Overrides Sounds if set (e.g. buttons/bell1.wav). |
| **Custom Locked Sound** (custom_locked_sound) | - | Filepath to a custom .wav sound to play when locked. Overrides Locked Sound if set. |
| **Custom Unlocked Sound** (custom_unlocked_sound) | - | Filepath to a custom .wav sound to play when unlocked. Overrides Unlocked Sound if set. |

**Spawnflags**: One new flag alongside the stock set:

| Value | Default | Description |
| --- | --- | --- |
| **8388608** (Require Line of Sight) | Off | Requires the player to have a clear line of sight to +use this entity. Off by default, so this entity can normally be +used through walls or other blocking geometry. |

To physically attach the button to another entity (e.g. a **func_pushable**), use the generic **Parent Entity** (parent) property described in the Entity Parenting section rather than a dedicated field.

> **EXTREMELY IMPORTANT**: Both the button AND the attached entity MUST have an Origin Brush, and these Origin Brushes MUST overlap at the exact same position in the world. If they do not, the button will be catapulted out of bounds when it attempts to attach! When attached, the button will not visually "push in" when activated (due to strict engine MOVETYPE_FOLLOW), but it will still function perfectly.

***func_rot_button** (the rotating/wheel-valve variant of this button) attaches the same way, for the same reason and with the same Origin Brush requirement. Older maps may still have a **sourceentity** key set on either button from before this was folded into generic parenting. That key still works, but new maps should use **parent** instead.*
