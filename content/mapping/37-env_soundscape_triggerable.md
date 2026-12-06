# env_soundscape_triggerable

A point entity that contains sound logic but has NO automatic activation. It must be triggered by a **trigger_soundscape** volume.

| Property | Default | Description |
| --- | --- | --- |
| **Soundscape Name** (soundscape) | - | The name of the soundscape definition in your map's soundscape file. |
| **Master** (master) | - | The targetname of a **multisource**. If set and the multisource is not triggered, this soundscape is disabled. |
| **Position 0-7** (position0 - position7) | - | Optional targets (usually **info_target**) to use as sound origins, same as on **env_soundscape**. |

**Spawnflags**:

| Value | Default | Description |
| --- | --- | --- |
| **1** (Start Disabled) | Off | The entity starts disabled. |
