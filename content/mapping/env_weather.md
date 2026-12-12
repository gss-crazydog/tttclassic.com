# env_weather

A point entity that adds weather effects to a map. Place it under sky: the particles fall from the sky directly above the entity. Triggering it turns it on and off, and a new round puts it back the way it started. To have weather in only part of a map, use **ttt_func_weather**.

| Property | Default | Description |
| --- | --- | --- |
| **Particle sprite** (fallsprite) | - | Path to the sprite to use for the falling weather effect. Required. |
| **Impact sprite** (impactsprite) | - | Path to the sprite to use for the impact effect on the ground. Required. |
| **Type** (type) | Snow | Type of weather effect. Changes the particle behavior. Options: Snow, Rain. |
| **X axis wind** (windx) | 15 | Wind level on the x-axis. |
| **X axis base wind** (minwindx) | 0 | Minimum wind level on the x-axis. |
| **Y axis wind** (windy) | 15 | Wind level on the y-axis. |
| **Y axis base wind** (minwindy) | 0 | Minimum wind level on the y-axis. |
| **Particle frequency** (frequency) | 500 | How many particles to draw per second. Recommended to stay between 1000 and 3000 for a heavier effect. |

**Spawnflags**:

| Value | Default | Description |
| --- | --- | --- |
| **1** (Start On) | Off | A named **env_weather** starts on with this set. One without a targetname is always on. |
