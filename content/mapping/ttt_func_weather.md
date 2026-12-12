# ttt_func_weather

A brush that sets the weather falling in its area, so a map can have snow in one place, rain in another and dry ground in a third. The weather belongs to the place: players outside see it fall there too. The zone covers everything above and below the brush, so it doesn't have to reach the sky. The sky must still be open above it, like for **env_weather**.

For weather that only falls in zones, give the **env_weather** a targetname and leave Start On unset. A global **env_weather** that is on still falls everywhere no zone covers. Where zones overlap, the smallest one wins. A map can have up to 32 zones, counted as they are first turned on.

Triggering it turns it on and off, and the weather already falling lands. A new round puts it back as it started.

| Property | Default | Description |
| --- | --- | --- |
| **Weather (env_weather)** (target) | - | The targetname of the **env_weather** whose settings fall here, used whether that **env_weather** is on or not. Leave it empty for a dry zone with no weather at all. |

**Spawnflags**:

| Value | Default | Description |
| --- | --- | --- |
| **1** (Start Off) | Off | The zone starts off, until it is triggered. |
