# Modifying Existing Map Entities

A **modify** block changes the keyvalues and/or spawnflags of an entity that's already part of the compiled map, rather than creating a new one. classname is always required and is checked first; targetname, origin, model, and near are optional extra filters that narrow the match further:

- **classname** alone: matches every entity of that classname in the map. Rarely what you want on its own, since it applies to all of them, but combines with the filters below.
- **classname** + **targetname**: matches every entity of that classname with that targetname. This is the most common form, and the safest one to use since it can't accidentally match an unrelated entity of a different type that happens to share the same targetname.
- **classname** + **origin**: matches the entity of that classname whose origin is **exactly** equal to the given origin, with no targetname needed. Useful for entities that don't have a targetname to key off, such as a lone breakable.
- **classname** + **model**: matches the entity of that classname whose model keyvalue is **exactly** equal to the given value. Most brush entities (func_door, func_breakable, etc.) compile with their origin set to 0 0 0, which makes the origin filter above useless for telling two of them apart. model (the compiled brush model, e.g. *137) is unique per brush entity and works where origin doesn't. Get the exact value from a map viewer/decompiler, the same as an exact origin value.
- **classname** + **near**: matches the single entity of that classname whose bounding-box center (not origin) is closest to the given position. Unlike origin, this is a nearby-position search, not an exact match, so the getpos tip in the Creating New Map Entities section works fine here. Stand next to the entity in-game and paste in the reported position. This is usually the easiest way to target a specific brush entity without a map viewer/decompiler. Only the single nearest match is affected, even if several entities of that classname exist in the map.
- Any combination of targetname + origin + model + near together, for the most specific possible match. (origin and near are rarely combined, since near already exists to work around origin being unreliable for brush entities.)

Unlike near, a modify block's origin and model matches are **exact**, so the getpos tip in the Creating New Map Entities section isn't precise enough for origin (it reports where the player is standing, not the entity's actual compiled origin). Get the exact origin/model value from a map viewer/decompiler, or from the original .map source if you have it, and paste it in verbatim. Staging a modification through the Modify Hub's "Get Entity at Crosshair" or "Modify Non-Solid Entities" sidesteps all of this: the game already knows the exact match criteria for whatever it found, so the resulting block is written correctly without needing a map viewer at all.

```
    "modify"
    {
        "classname"     "func_door"
        "targetname"    "door1"
        "health"        "9999"
    }

    "modify"
    {
        "classname"     "func_breakable"
        "origin"        "256 128 0"
        "spawnflags"    "8"
        "health"        "500"
    }

    "modify"
    {
        "classname"     "func_door"
        "model"         "*64"
        "+targetname"   "foo_door_1"
    }

    "modify"
    {
        "classname"     "func_breakable"
        "near"          "260 130 0"
        "health"        "500"
    }
```

The first block above sets health to 9999 on every func_door in the map targetnamed door1. The second sets spawnflags to 8 and health to 500 on the func_breakable whose origin is exactly 256 128 0, the same way a spawnflags value is worked out in the Creating New Map Entities section. The third gives a targetname of foo_door_1 to the func_door whose compiled model is *64 (see below for why targetname needs a + prefix here). The fourth sets health to 500 on whichever func_breakable is nearest to 260 130 0, without needing its exact compiled origin.

### Setting a keyvalue whose name is also a filter key (+targetname)

targetname, classname, origin, model, and near are reserved as filter keys in a modify block, so they can't normally be used to set that keyvalue on the matched entity. A plain targetname key is always read as "match entities with this targetname," never as "set this targetname." This is a problem for an entity that has no targetname yet to filter on (a model- or near-matched brush entity, for example) if what you actually want is to *give* it one so it can be triggered by other entities.

Prefix the key with + to set it as a literal keyvalue instead of using it as a filter, as in the +targetname example above. This works for any of the five reserved names, though +targetname is by far the most common use. It's the only way to add a targetname to an entity that doesn't already have one.
