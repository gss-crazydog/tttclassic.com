# env_soundscape

A point entity that plays a background ambient sound based on a sphere radius and line-of-sight (trace) to the player.

| Property | Default | Description |
| --- | --- | --- |
| **Soundscape Name** (soundscape) | - | The name of the soundscape definition in your map's soundscape file (e.g., maps/{mapname}_soundscapes.txt). |
| **Radius** (radius) | 128 | The distance in Hammer units where the soundscape becomes active. A negative value means infinite range, so only line of sight is checked. |
| **Master** (master) | - | The targetname of a **multisource**. If set and the multisource is not triggered, this soundscape is disabled. |
| **Position 0-7** (position0 - position7) | - | Optional targets (usually **info_target**) to use as sound origins. Rules in the soundscape file can reference these by index. |

**Trace Check**: The engine performs a trace from the entity to the player's ears. If the path is blocked by walls, the sound will not trigger.

**Spawnflags**:

| Value | Default | Description |
| --- | --- | --- |
| **1** (Start Disabled) | Off | The entity starts disabled. |

---

## Map-Specific Soundscapes

Soundscapes are defined in a text file located in the maps/ directory, named {mapname}_soundscapes.txt. For example, _ttt_warehouse_soundscapes.txt.

Make sure to add the soundscapes file to your map's res file.

Example definition:

```
"warehouse.ambient"
{
    "fadeintime" "2.5"
    "fadeouttime" "3.0"

    "playlooping"
    {
        "wave" "ambience/wind2.wav"
        "volume" "0.5"
        "pitch" "100"
        "attenuation" "1.0"
        "position" "0" // Uses position0 target on the entity
    }

    "playrandom"
    {
        "time" "10, 20"
        "volume" "0.5, 1.0"
        "pitch" "90, 110"
        "attenuation" "0.5, 1.5"
        "position" "random" // Picks a random position 36 units from player
        "wave"
        {
            "name" "ambience/creak1.wav"
            "weight" "0.8"
            "overridevolume" "1.0"
        }
        "wave"
        {
            "name" "ambience/creak2.wav"
            "weight" "0.2"
        }
    }
}
```

**Top-Level Properties**

| Property | Description |
| --- | --- |
| **fadeintime** | Seconds to crossfade in when this soundscape becomes active for a player. Applies to the whole soundscape, not a single rule. |
| **fadeouttime** | Seconds to crossfade out when this soundscape stops being active for a player. |

**Rule Properties**

| Property | Description |
| --- | --- |
| **wave** | Path to the sound file. Alternatively, this can be an object with the properties listed below. |
| **rndwave** | A block that can contain multiple basic wave string entries. (Note: it is recommended to use wave objects with weight instead for advanced random selection). |
| **time** | Only for playrandom rules. The time interval in seconds between sounds playing. Can be a single value or a range "min, max". Each sound is played once, so use sounds without a loop point. Most of the stock ambience/ drones, winds and hums have one: played by a playrandom rule they never end and pile up, and nothing stops them. |
| **volume** | Sound volume. Can be a single value or a range "min, max". |
| **pitch** | Sound pitch. Can be a single value or a range "min, max". |
| **attenuation** | Sound falloff. 0 is no falloff (global), >0 increases falloff. |
| **position** | 0-7 (corresponds to an entity target), "random" (stable random spot near player), or a range "min, max" (picks a random target from that range). |
| **origin** | Overrides position with an explicit world coordinate, separated by spaces ("x y z"). |

**wave** object properties (when used as an object instead of a bare path):

| Property | Description |
| --- | --- |
| **name** | Path to the sound file. |
| **weight** | Selection chance weight (relative to other waves in the rule). |
| **overridevolume** | Overrides the rule's volume for this specific wave. Can be a range "min, max". |
| **overridepitch** | Overrides the rule's pitch for this specific wave. Can be a range "min, max". |
| **overrideattenuation** | Overrides the rule's attenuation for this specific wave. Can be a range "min, max". |

**Soundscape Inheritance (playsoundscape)**
You can include rules from another soundscape using the playsoundscape block. This is useful for creating variations or inheriting common ambient rules.

```
"indoor.base"
{
    "playlooping" { "wave" "ambience/hum.wav" "volume" "0.2" }
}

"warehouse.room1"
{
    "playsoundscape" { "name" "indoor.base" }
    "playrandom"
    {
        "time" "10, 20"
        "volume" "0.5, 0.8"
        "pitch" "90, 110"
        "rndwave" { "wave" "ambience/creak1.wav" "wave" "ambience/creak2.wav" }
    }
}
```

If the parent soundscape defines fadeintime or fadeouttime, they will also be inherited unless overridden in the child soundscape.
