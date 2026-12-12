# Creating New Map Entities

The second **entity** block in the example in the Entity File Format section above is a **ttt_traitor_button**, one of the entities that aren't part of the "Add Entity" menu's fixed categories (spawnpoints, items, ammo). It's placed and configured entirely by hand: target, delay, and description are passed straight through as its keyvalues, and its spawnflags value of 1025 turns on both the "Require Line of Sight" and "Start Locked" flags at once (see below for how that number is worked out).

The third entity block in that example is a **trigger_hurt**, a brush entity that normally gets its size from a brush compiled into the map's BSP. Entities created by this system have no BSP geometry of their own, so brush entities normally need an explicit bounding box instead: add mins and maxs keys to the block. Both are offsets from origin, the same convention the engine itself uses for an entity's bounding box, so origin acts as the box's center when mins and maxs are opposite of each other (as in the example, a 128-unit cube centered on 256 128 0). mins/maxs are optional and independent of each other; omitting both leaves the entity to size itself as normal (e.g. a point entity that sets its own hull). The Advanced Editor Panel's "Use Custom Bounding Box" field sets the same two keys interactively.

## Creating an Invisible Clip Volume

**ttt_clip** blocks players, monsters, and projectiles like a solid wall, but has no visible model of its own. It uses the same mins/maxs bounding box convention described above, defaulting to a 32-unit cube (-16 -16 -16 to 16 16 16) if both are omitted. It can be toggled: give it a targetname and Use it from a button or trigger to flip its blocking on and off, and a spawnflags value of 1 ("Start Off") makes it spawn already off until triggered.

```
"entity"
{
    "classname"     "ttt_clip"
    "origin"        "256 128 0"
    "mins"          "-64 -64 -64"
    "maxs"          "64 64 64"
    "targetname"    "clip1"
    "spawnflags"    "1"
}
```

ttt_clip is only available through this file, not through a map editor. A mapper placing real solid geometry in the map is normally the better tool for blocking off an area. It's meant for closing off a spot a compiled map didn't already account for, without needing to decompile and recompile the map.

## Creating a Visible Brush (Copying an Existing Brush Entity)

GoldSrc can't compile new level geometry at runtime, so there's no way to build brand new brush shapes from this file. There is one exception to the "brush entities need mins/maxs" rule above, though: a model key whose value is the compiled BSP submodel reference of a brush entity already in the map (e.g. ***47**, as opposed to a .mdl studio model path) makes a brush entity render and collide as an exact copy of that entity's brush. No mins/maxs needed, since model gives it real geometry instead of an invisible hull:

```
"entity"
{
    "classname"     "func_wall"
    "origin"        "256 128 0"
    "model"         "*47"
}
```

Use **func_wall** for a copy that should stay solid (blocks movement and bullets, same as most brush entities), or **func_illusionary** for a walk-through decorative copy. Origin here works exactly the same as it does for any other entity in this file (see the getpos tip below).

**World geometry can't be copied.** Only brush entities (a func_wall, func_illusionary, func_door, func_breakable, and so on) have a submodel of their own. The map's ordinary geometry, such as its floors, walls and ceilings, is all compiled into the worldspawn model (*0) as one piece, so there is no *N value for an individual wall or floor, and *0 itself isn't supported as a model value. If you need a solid blocker where the map has none, use ttt_clip (see above).

Finding the right *N value takes a map viewer/decompiler that can list a map's brush entities and their compiled model indices, the same tooling model-based modify/remove blocks (see the Modifying Existing Map Entities section) rely on. There's no in-game way to read it off directly.

**No custom sizing.** The brush's shape is fixed at whatever it was compiled at. Don't add mins/maxs alongside a model key expecting to resize it. Doing so only overrides the entity's invisible collision box, not what's actually drawn, so the two would end up mismatched (solid where nothing is visible, or walkable through part of the visible shape).

**Tip**: To find the origin/angles values for a specific spot when hand-editing this file, stand at that spot in-game and run the **getpos** console command. It prints your current position and view angles, which you can paste directly into these fields.

**Working out a spawnflags value**: spawnflags is a single number that can turn on more than one flag at once. Each flag an entity supports has its own number (always a power of 2, e.g. 1, 2, 4, 1024), and to enable several of them together you add those numbers up. For example, ttt_traitor_button's "Require Line of Sight" flag is 1 and its "Start Locked" flag is 1024, so a spawnflags value of 1025 turns both on at once (1 + 1024), while a value of 1 would turn on only "Require Line of Sight". This is the same value Hammer/JACK writes when you tick spawnflag checkboxes in its entity properties dialog (or the Advanced Editor Panel's own Spawnflags checkboxes, which write the same combined number), so if you're not sure what a combined value should be, ticking the boxes there and reading back the resulting number works too.

Because any keyvalue can be included, hand-editing this file can create and configure any point entity the server supports. See the TTT Classic Mapping guide for each entity's available keyvalues and spawnflags:

[TTT Classic Mapping](mapping.html)
