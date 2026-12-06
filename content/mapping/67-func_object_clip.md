# func_object_clip

An invisible wall that only objects run into: **func_pushable**s, corpses and dropped weapons, or only the func_pushables Object Name matches. Players walk through it and shots pass. Build it from CLIP brushes. An object carried with the Magneto Wrench stops at the wall and stays behind if its carrier keeps going, until they are too far away and it drops.

| Property | Default | Description |
| --- | --- | --- |
| **Object Name** (object_name) | - | Optional. Only func_pushables whose name matches are stopped. Not case sensitive. End with * to match every name starting with the text before it (crate*). |

**Spawnflags**:

| Value | Default | Description |
| --- | --- | --- |
| 1 | Off | Start Off. Triggering it switches it on and off. |
