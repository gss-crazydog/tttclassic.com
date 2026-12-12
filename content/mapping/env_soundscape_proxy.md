# env_soundscape_proxy

A point entity that inherits its sound settings and weighted logic from a root **env_soundscape**. Cannot be linked to another proxy.

| Property | Default | Description |
| --- | --- | --- |
| **Root Soundscape Name** (MainSoundscapeName) | - | The targetname of the entity to copy from. Must be an **env_soundscape** or **env_soundscape_triggerable**, not another proxy. |
| **Radius** (radius) | 128 | The distance in Hammer units where the soundscape becomes active. A negative value means infinite range (distance is not checked, only line of sight). Leave at 0 to inherit the root's radius. |
| **Master** (master) | - | The targetname of a **multisource**. Gates this proxy's own enabled state, independently of the root soundscape's master. |
| **Position 0-7** (position0 - position7) | - | Optional targets (usually **info_target**) to use as sound origins, same as on **env_soundscape**. |
