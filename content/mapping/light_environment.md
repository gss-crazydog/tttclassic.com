# light_environment

Makes the map's sky emit light. The engine also lights a player or other model with the sky's color when a ray along the sky's direction reaches a sky face. That ray passes through a func_illusionary, so a fake sky under the real one does not stop it, and models in a night alley under a fake night sky come out as bright as the sun.

**Keyvalues**:

| Property | Default | Description |
| --- | --- | --- |
| **Pitch** (pitch) | 0 | A negative number gives downward pitch, which is normally what you want. |
| **Brightness** (_light) | 255 255 128 200 | The color (RGB), then the brightness. |

**Spawnflags**:

| Flag | Name | Description |
| --- | --- | --- |
| 2 | Don't Light Models | Models take the light of the floor under them everywhere on the map, never the sky's color. The world is lit the same as without it. It applies to the whole map, so outdoor players lose the sun's shading from above and look a little flatter. |
