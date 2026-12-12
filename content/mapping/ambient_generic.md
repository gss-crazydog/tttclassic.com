# ambient_generic

Universal ambient sound source. Its stock keyvalues (WAV Name, Volume, Dynamic Presets, pitch/fade/LFO controls, and so on) are unchanged. TTT adds a custom radius:

| Property | Default | Description |
| --- | --- | --- |
| **Custom Radius** (custom_radius) | 0 | Distance in units at which the sound fades out to silence. 0 uses the radius spawnflags. Any other value overrides them, Play Everywhere included. The smallest radius the engine can play is 251. |

For reference, the spawnflags fade out at 500 (Small Radius), 800 (Medium Radius, also used when none is set) and 1250 (Large Radius).

To attach the sound to a moving entity (a platform, door, or vehicle), use the generic **Parent Entity** (parent) property described in the Entity Parenting section rather than a dedicated field.

**Note**: If the target is a brush entity, it **must** have an Origin Brush for the attachment to work correctly, and that Origin Brush must sit at the exact same point as the **ambient_generic**'s own origin. See the Entity Parenting section for the full same-origin requirement.

*Older maps may still have a **sourceentity** key set on this entity from before it was folded into generic parenting. That key still works, but new maps should use **parent** instead.*
