# ttt_flashlight

Configures the flashlight for this map: whether it's allowed, and its radius/color. If no **ttt_flashlight** entity is placed, the flashlight uses its default (engine) appearance and whether it's allowed falls back to the server cvar mp_flashlight.

| Property | Default | Description |
| --- | --- | --- |
| **Enabled** (enabled) | Yes | Whether players are allowed to use the flashlight on this map. When a **ttt_flashlight** entity is present, this takes precedence over mp_flashlight. It can allow the flashlight even if mp_flashlight is 0, or disable it even if mp_flashlight is 1. |
| **Radius** (radius) | 80 | The size of the flashlight's dynamic light. |
| **Flashlight Color (R G B)** (rendercolor) | 255 255 255 | The color of the flashlight's dynamic light. |

Only one **ttt_flashlight** entity is used per map. If more than one is placed, the first one found wins.

**Precedence (highest to lowest):**

1. ttt_flashlight_override server cvar, if set to 0 or 1. It applies inside a **ttt_trigger_flashlight** and on a map with a **ttt_flashlight** entity. Elsewhere it has no effect.
2. A **ttt_trigger_flashlight** the player is inside. Block beats Allow.
3. The **ttt_flashlight** entity's Enabled setting, if the entity is present.
4. mp_flashlight, used only when the map has no **ttt_flashlight** entity at all.
