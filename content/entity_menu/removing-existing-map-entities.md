# Removing Existing Map Entities

A **remove** block deletes an entity that's already part of the compiled map instead of changing it. It uses the exact same classname/targetname/origin/model/near matching rules as a modify block in the Modifying Existing Map Entities section above (classname required and checked first; targetname/origin/model/near optionally narrow the match further, near matches only the single nearest entity), and the same exact-origin/exact-model caveat applies. remove blocks have no keyvalues to set, so the + prefix escape from the Modifying Existing Map Entities section doesn't apply here.

```
    "remove"
    {
        "classname"     "weapon_shotgun"
        "targetname"    "extra_shotgun"
    }

    "remove"
    {
        "classname"     "func_breakable"
        "origin"        "256 128 0"
    }

    "remove"
    {
        "classname"     "func_breakable"
        "near"          "260 130 0"
    }
```

The first block above deletes the weapon_shotgun in the map targetnamed extra_shotgun. The second deletes the func_breakable whose origin is exactly 256 128 0. The third deletes whichever func_breakable is nearest to 260 130 0, without needing its exact compiled origin. A removed entity never spawns at all, the same as if it had been deleted from the map's source file and recompiled, except for a near match, which (like a near modify block) is only resolved once every entity in the map has finished spawning, so the entity briefly exists before being removed.
