# Custom Monsters (monster_custom)

A custom monster is a stock monster with its own model, sounds, name, icon and settings. It is defined once in a file, and any map can place it. TTT ships one, `zomboss`, a zombie in the larger `models/zomboss.mdl`.

A definition is a file `scripts/monsters/<name>.vdf` in the game folder (or the server's `ttt` folder). The file name is the definition's name. It has at most 23 letters, digits or `_`, does not start with `monster_`, and is not the name of a stock monster without its prefix (`zombie`).

```
"ttt_monster"
{
	"base"         "monster_zombie"
	"name"         "Zombie Boss"
	"icon"         "icon_zomboss"
	"model"        "models/zomboss.mdl"
	"blood"        "yellow"
	"health"       "150"
	"damagescale"  "1.5"
	"sounds"
	{
		"zombie/zo_pain1.wav"   "zomboss/pain1.wav;zomboss/pain2.wav"
		"zombie/zo_idle1.wav"   ""
	}
}
```

| Key | Description |
| --- | --- |
| **base** | Required. Classname of the stock monster it is, such as `monster_zombie`. |
| **name** | Its name in body search and the round report. Empty uses the base monster's name. At most 47 bytes. |
| **icon** | Its icon in body search: a TGA in `gfx/vgui/icons`, named without `.tga`. Empty uses the base monster's icon. Players download it. |
| **model** | A studio model it wears instead of the base monster's. Empty keeps the base model. |
| **skin**, **body** | Skin and body group numbers of the model. |
| **blood** | `red`, `yellow` (`green` is the same) or `none`. Empty keeps the base monster's. |
| **sounds** | Sounds it plays in place of the base monster's, one line each. See below. |
| Any other key | A keyvalue given to the base monster before the map's own: `health`, `damagescale`, `speedscale`, `hunt`, `nickname`, `rendermode`, `renderamt`, `rendercolor`, `renderfx`, `allow_item_dropping`, or a key of that monster type. |

**Sounds**: the key is a sound the base monster plays, as its path under `sound/` (`zombie/zo_pain1.wav`) or as a sentence (`!HG_ALERT3`). A sentence name without its number (`!HG_ALERT`) stands for the whole group. The value is the replacement, or several separated by `;`, one picked at random each time. An empty value silences the sound. Replacements download to players.

**Model**: it needs the same animations as the base monster's model, since the monster picks them by activity and its attacks land on their events. A reskin, or a model on the same skeleton, is the safe choice. Bullets hit the model's own hitboxes, so they must fit its mesh. The monster's size for movement and collision stays the base monster's.

**Placing one**:
- **monster_custom**, with **Monster Definition** (monstertype) set to the definition's name. Its other keyvalues (position, name, spawnflags, health and so on) go to the monster and win over the definition's. A keyvalue left at the editor's default (health 0, damage scale 1, speed scale 1, hunt No, render settings 0) keeps the definition's value.
- **monstermaker**, with **Monster Type** (monstertype) set to the definition's name. Children's keyvalues left at their default keep the definition's values.

Notes:
- Body search and the round report name a custom monster by its own name and icon, also when its projectile does the kill. A nickname is added to it: "Steve the Zombie Boss". The kill feed shows the base monster's icon.
- It keeps everything at a round restart.
- Definitions are read again on every map load, so an edited file applies from the next map. Only the server needs the `.vdf` files.
- An unknown definition, a file with errors and a missing model, sound or icon are written to the server's log. A `monster_custom` with an unknown definition makes nothing. A missing file keeps the base monster's own.
- A definition is ready for use when the map loads. One the map did not use while loading cannot be used later in the round (for example from the entity menu), since its files must be precached at load.
