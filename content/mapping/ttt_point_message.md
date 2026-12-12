# ttt_point_message

Displays floating world-space text near the entity's origin to nearby players.

| Property | Default | Description |
| --- | --- | --- |
| **Message** (message) | - | The text content that will be displayed. Text is center-aligned. Use \n to insert a line break. Long lines are automatically word-wrapped. |
| **Range** (range) | 512 | The maximum distance in units from the entity's origin at which the text is visible. Text scales down (in steps) as the player nears the edge of this range. |
| **Color (R G B)** (textcolor) | 255 255 255 | The color of the text, defined by three numbers for Red, Green, and Blue (e.g., "255 0 0" for red). |
| **Parent Entity** (parent) | - | (Optional) Name of the parent entity to follow. Requires the **ttt_point_message** to have a targetname to sync movement correctly. |

**Role filtering**: Restrict visibility to specific roles by adding a key named after the role (e.g. traitor, detective) set to 1. Add all set to 1 to make it visible to everyone regardless of role, including any custom/future roles. If no role filtering key is specified, it is visible to nobody.

**Spawnflags**:

| Value | Default | Description |
| --- | --- | --- |
| **1** (Start Disabled) | Off | The message starts hidden and must be enabled via triggers. |
| **2** (Require Line of Sight) | On | Requires an unobstructed line of sight to the entity's origin to display. |

**Toggling**: Trigger this entity with a **trigger_relay**: On = show, Off = hide, Toggle = toggle.
