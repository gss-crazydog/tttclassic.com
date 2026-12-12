# env_fog

Controls client-side fog settings. This entity can be triggered to apply its settings to players.

| Property | Default | Description |
| --- | --- | --- |
| **Start Distance** (startdist) | 1 | The distance in units from the player where the fog effect begins. |
| **End Distance** (enddist) | 500 | The distance in units from the player where the fog becomes fully opaque. This value also limits the maximum visibility distance for monsters. |
| **Radius** (radius) | 0 | If 0 (default), this fog is global and affects every player regardless of position. If greater than 0, only affects players within this distance (Hammer units) of this entity, subject to line of sight (see spawnflags below). |
| **Fog Color (R G B)** (rendercolor) | 0 0 0 | The color of the fog, specified as three Red, Green, and Blue values. |

**Spawnflags**:

| Value | Default | Description |
| --- | --- | --- |
| **1** (Start On) | Off | If checked, this fog configuration is applied to players when the map loads. |
| **2** (Ignore Line of Sight) | Off | Only meaningful when Radius is greater than 0. If set, the fog affects players within Radius even through walls. Has no effect on global (Radius 0) fog. |
| **4** (Sky Not Fogged) | Off | If set, the skybox stays clear instead of fading into the fog, like the 2D skybox in Source. The map is still fogged up to the sky faces, and the sky fades into the fog toward the horizon so the fogged world blends into it. Don't use it on a map with a 3D skybox, the sky would be drawn over its models. |

**Role Support**: You can create role-specific fog settings by adding keys in the format rolename_startdist and rolename_enddist. These aren't SmartEdit-visible fields. Add them by hand (or via FGD edits) if your editor requires a declared key.

- Example: traitor_startdist set to 200 will override the start distance for Traitors.
- Example: detective_enddist set to 1000 will override the end distance for Detectives.

**Multiple Zones:**
Fog is tracked per-player, so you can place multiple **env_fog** entities in a map. Each player is affected by whichever zone is currently closest to them among those they're within range (and line of sight) of. If none are in range, the map's global fog (Radius 0, if any) is used as a fallback. Monster AI visibility distance also respects whichever zone is nearest to the monster.
