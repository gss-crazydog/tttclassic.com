# Entity File Format

The system stores all entity and setting data in a map-specific file, located at **maps/<mapname>_ttt.vdf**. While it is recommended to use the in-game menu, this file can be manually edited.

The file uses Valve's VDF (KeyValues) format:

```
"ttt_entities"
{
    "version"    "2"

    "settings"
    {
        "replacespawns"    "1"
    }

    "entity"
    {
        "classname"     "info_player_deathmatch"
        "origin"        "0 0 0"
        "angles"        "0 0 0"
    }

    "entity"
    {
        "classname"     "ttt_traitor_button"
        "origin"        "128 64 0"
        "angles"        "0 90 0"
        "spawnflags"    "1025"
        "target"        "door1"
        "delay"         "5"
        "description"   "Open Door"
    }

    "entity"
    {
        "classname"     "trigger_hurt"
        "origin"        "256 128 0"
        "mins"          "-64 -64 -64"
        "maxs"          "64 64 64"
        "damage"        "10"
    }
}
```

- **settings**: Holds the Map Settings toggles described in the Map Settings section, as key-value pairs.
- **entity**: One block per placed entity. classname is required; origin, angles, and spawnflags are all optional and default to zero if omitted. Any other key in the block is passed straight through as one of the entity's keyvalues when it's spawned. See the Creating New Map Entities section for a full walkthrough.
- **modify**: One block per change applied to an entity that's already part of the map. See the Modifying Existing Map Entities section. These can be hand-written, or produced by staging a modification in the Modify Hub and saving.
- **remove**: One block per entity that's already part of the map but should be deleted instead. See the Removing Existing Map Entities section. Like modify blocks, these can also be produced by the Modify Hub.

*Map configs saved in the older plain-text format (maps/<mapname>_ttt.txt) are still read automatically if no .vdf file exists for the map yet. Saving from the menu converts the config to the new .vdf format and removes the old .txt file. Older configs (of either format) may also use "ttt_playerspawn" instead of "info_player_deathmatch" for a spawn point's classname. This is still read correctly, but is no longer written by the menu.*
