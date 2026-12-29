# The Definition

A script returns one table that describes the weapon. This is a complete gun:

```lua
return {
	weapon_name = "weapon_my_rifle",
	name = "My Rifle",

	view_model = "models/v_sg552.mdl",
	player_model = "models/p_sg552.mdl",
	world_model = "models/w_sg552.mdl",
	anim_ext = "mp5",
	animations = { idle = 0, reload = 1, draw = 2, shoot = 3, shoot_count = 3 },

	item_info = { ammo = "smg", max_clip = 25, slot = SLOT_PRIMARY },
	primary = { damage = 18, cycle_time = 0.11, sound = "weapons/sg552-1.wav" },
	reload = { time = 3.2 },
}
```

If a value is wrong, the server log names it.

| Key | Default | Description |
|-----|---------|-------------|
| `weapon_name` | required | `weapon_` followed by lowercase letters, digits and `_`, up to 24 characters in all. |
| `name` | required | The name players see, up to 32 characters. It can be a token, see "Translations". |
| `view_model` | | The model in the player's own view (`v_`). Without one, the hands are empty, as with the Health Station. |
| `player_model` | | The model other players see in their hands (`p_`). Without one, they see empty hands. |
| `world_model` | required | The model on the ground (`w_`). |
| `world_animation`, `world_bodygroups` | | Poses the model on the ground, for a model that holds more than that, such as `v_tripmine.mdl` (`world_animation = 8, world_bodygroups = { 1, 1 }`). `world_animation` is the number of an animation, and `world_bodygroups` lists the part to show of each body group, group 0 first. |
| `animations` | | The animations of the view model, see below. |
| `anim_ext` | `onehanded` | How other players see it held: `ak47`, `c4`, `carbine`, `disc`, `dualpistols`, `grenade`, `holster`, `knife`, `m249`, `mp5`, `onehanded`, `rifle`, `shieldknife` (a riot shield), `shotgun` or `tripmine`. |
| `icon` | `icon_bullet` | The name of a picture in `gfx/vgui/icons`, without `.tga`. |
| `help` | | `{ primary = "...", secondary = "..." }`. Explains the buttons when a player holds the weapon. Up to 80 characters each. |
| `right_handed` | `false` | Set to `true` when the view model was made for the right hand. |
| `deploy_time` | | Seconds between drawing the weapon and the first shot, 0 to 10. |
| `silent` | `false` | Victims die without a scream, as with the knife. |
| `silenced` | `false` | Marks the gun as quiet for scripts that listen for shots. Choose a quiet `sound` to match. |
| `hide_viewmodel_lan` | `false` | Hides the view model in LAN party mode, so players beside you can't see a Traitor weapon on your screen. |
| `precache` | | `{ models = {}, sounds = {} }`. List every other model, sprite and sound the script uses, up to 16 models and sprites and 32 sounds. |

A map has room for a limited number of models. On a map that is nearly full, weapons with new models are skipped and players see a message. Weapons that use the game's own models fit on more maps.

## `animations`

Each animation of a model has a number. Open your view model in a model viewer to find them.

| Key | Plays |
|-----|-------|
| `idle`, `fidget` | While the weapon is held still. |
| `draw` | When it is drawn. |
| `shoot` | For each shot. With `shoot_count` (1 to 8) it picks one of several that follow each other, starting at `shoot`. |
| `reload` | During a reload. |
| `reload_start`, `reload_end` | Before and after loading single shells. |
| `shoot_secondary`, `shoot_secondary_count` | For the alternate fire. |
| `idle_empty`, `fidget_empty`, `draw_empty`, `shoot_empty`, `shoot_secondary_empty` | The same, with an empty magazine. |

You can list only the ones your model has. The game uses the closest match for the rest.

## `item_info`

| Key | Default | Description |
|-----|---------|-------------|
| `ammo` | none | `"9mm"`, `"smg"`, `"357"`, `"762"` or `"buckshot"`, or your own ammo type, see below. |
| `max_ammo` | set by the ammo | How much ammo a player can carry, up to 254. |
| `max_clip` | `-1` | Magazine size, up to 254. `-1` fires straight from the carried ammo. Set only `max_clip` and leave out `ammo` to make a weapon with a fixed number of uses. |
| `slot` | `SLOT_SECONDARY` | Where the weapon is carried: `SLOT_PRIMARY`, `SLOT_SECONDARY`, `SLOT_GRENADE`, `SLOT_EQUIPMENT_WEAPON` or `SLOT_EQUIPMENT`. |
| `auto_spawnable` | `false` | Random weapon spawners can place it. |
| `groups` | | Up to 8 group names, such as `{ "smg" }`. |
| `exhaustible` | `false` | The weapon and its ammo are one thing, like a grenade. |
| `no_drop` | `false` | The player keeps it for the round. |
| `no_crosshair` | `false` | Hides the crosshair. |
| `no_auto_switch_to` | `false` | Players switch to it by hand only. |
| `no_auto_switch_empty` | `true` | It stays in the hands when it is empty. |
| `select_on_empty` | `true` | It can be selected when it is empty. |

## Your own ammo type

Write a table for `ammo` to make a new type:

```lua
item_info = {
	ammo = {
		name = "power_cell",
		label = "Power cells",
		hud_label = "Cell",
		max_carry = 24,
		model = "models/w_gaussammo.mdl",
		pickup = 6,
		random = true,
	},
},
```

| Key | Default | Description |
|-----|---------|-------------|
| `name` | required | A new name of lowercase letters, digits and `_`, up to 16 characters. |
| `label` | the name | What players see when they pick it up, up to 32 characters. |
| `hud_label` | none | Shown beside the ammo count, up to 8 characters. |
| `max_carry` | `60` | How much a player can carry, 1 to 254. |
| `model` | a weapon box | The model of the ammo on the ground. |
| `pickup` | `0` | Rounds in one pickup, up to 254. Set it, together with `model`, to let players find this ammo on the map. |
| `random` | `false` | Random ammo spawners can place it. |

- The pickup is called `ammo_` and the name. For this example, `ttt_give me ammo_power_cell` gives you one.
- Random weapon spawners put the ammo beside the weapon.
- Several weapons can share one ammo type. Write the same table in each script.
- Include your own name or your weapon's name in `name` to keep it unique.
- All scripts together can add about 40 ammo types.
- After changing a weapon's ammo type, enter `changelevel`.

## `primary`

What happens when the player fires.

| Key | Default | Range | Description |
|-----|---------|-------|-------------|
| `damage` | `0` | 0 to 1000 | Damage per bullet. |
| `shots` | `1` | 1 to 32 | Bullets per shot. |
| `cycle_time` | `0.1` | 0.03 to 60 | Seconds between shots. |
| `automatic` | `true` | | Keeps firing while the button is held. |
| `cone` | `0.02` | 0 to 1 | Spread. 0 is perfectly accurate. |
| `distance` | `8192` | up to 8192 | Range in units. |
| `recoil` | `1` | 0 to 50 | How hard the view kicks. |
| `ammo_cost` | `1` | 0 to 254 | Ammo used per shot. |
| `burst` | | | `{ count = 3, interval = 0.06 }` fires several shots at once. `cycle_time` starts after the last one. |
| `sound` | | | The sound of a shot. |
| `shell` | | | The model of the ejected shell. |
| `muzzle_flash` | `true` | | Lights up the muzzle. |
| `event` | | | Uses the sound and effects of a built-in gun, such as `ak47` or `deagle`. |
| `bullet_type` | `BULLET_PLAYER_9MM` | | `BULLET_PLAYER_9MM`, `BULLET_PLAYER_MP5`, `BULLET_PLAYER_357`, `BULLET_PLAYER_BUCKSHOT`, `BULLET_PLAYER_762` or `BULLET_PLAYER_556`. |

## `secondary`

The alternate fire. It has the same keys as `primary` and uses the same magazine:

```lua
secondary = { shots = 24, damage = 8, ammo_cost = 2, cycle_time = 1.6, cone = 0.16, sound = "weapons/dbarrel1.wav" },
```

Add `switch = true` to make the button change the fire mode. The primary attack then fires the `secondary` until the button is pressed again. The `label` tells the player which mode is on, up to 32 characters:

```lua
primary = { damage = 12, cycle_time = 0.1, label = "Automatic" },
secondary = { switch = true, damage = 14, cycle_time = 0.5, automatic = false, burst = { count = 3 }, label = "Burst fire" },
```

The secondary attack button does one job, so choose one of `secondary`, `scope` and `ads`. For anything else, use the hook `on_secondary_attack`. Bots use the primary attack.

## `reload`

| Key | Default | Description |
|-----|---------|-------------|
| `style` | `"magazine"` | `"magazine"`, or `"shells"` to load one at a time. |
| `time` | `1` (`0.45` for shells) | Seconds the reload takes, or seconds per shell. |
| `start_time` | `0.5` | Seconds before the first shell. |
| `sound` | | Plays at the start, or as each shell goes in. |
| `start_sound`, `end_sound` | | Shells only. Play before the first shell and after the last one, such as the pump of a pump shotgun. |

Shell sounds work like the game's own shotguns. When an animation of the view model plays a sound itself, the player holding the weapon hears that one instead, and other players hear the sound named here.

## `scope` and `ads`

Both use the secondary attack button.

- `scope` zooms in. `fovs = { 40, 20 }` gives up to four zoom levels from 5 to 85 degrees, where smaller numbers zoom in more. `unscoped_crosshair = true` shows the crosshair while zoomed out.
- `ads` aims down the sights. `right`, `forward`, `up`, `pitch`, `yaw` and `roll` move the view model, and `fov` zooms.

## `shop`

Puts the weapon in the buy menu.

| Key | Default | Description |
|-----|---------|-------------|
| `roles` | required | `{ "traitor" }`, `{ "detective" }` or `{ "traitor", "detective" }`. |
| `price` | `1` | Credits, 1 to 10. |
| `limited` | `false` | Can be bought once per round. |
| `description` | | Text in the buy menu, up to 400 characters. |
| `bot_score` | `0` | How much bots want it, up to 100. |

## `bot`

`min_range` and `max_range` (default 500) are the distances in units at which bots like to use the weapon.

## `predicted`

Values that the server and the player's game share, such as a charge or a cooldown. Read "Server and client" in the next section to learn when you need them.

```lua
predicted = { charge = "float", cooldown = "timer" },
```

| Type | How many | Description |
|------|----------|-------------|
| `"timer"` | 1 | Counts down to 0 by itself, in seconds. |
| `"float"` | 2 | A number with decimals. |
| `"int"` | 3 | A whole number from -511 to 511. |

Read and write them as `weapon.predicted.charge`.
