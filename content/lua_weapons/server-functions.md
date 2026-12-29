# Server Functions

Many of these functions take a `source`. This is the weapon, equipment, projectile or placed item that does the action. Its owner gets the credit for a kill.

## Entities

You get entities from `weapon.owner`, from events, from a trace, or by searching for them.

| Function | Description |
|----------|-------------|
| `entities.players()` | A list of all living players. |
| `entities.in_sphere(center, radius)` | A list of everything near a point. |
| `entities.find({ class, target_name, center, radius })` | A list of up to 64 entities that match everything you give. `class` can end in `*`, as in `"func_*"`. `radius` is 512 by default. |

Every entity has:

| Property or function | Description |
|----------------------|-------------|
| `origin`, `center` | Its position and its middle. For doors and other parts of the map, use `center`. |
| `mins`, `maxs` | The lowest and highest corner of the box around it, as positions in the world. `maxs - mins` is its size. |
| `angles`, `velocity`, `eye_position`, `aim_direction` | How it is turned, how it moves, and where it looks. |
| `health`, `max_health`, `alive` | |
| `class_name` | What it is, such as `"player"` or `"func_door"`. |
| `target_name` | The name the mapper gave it. |
| `name`, `model`, `index` | `index` is a number you can use as a key in a table. |
| `solid`, `visible`, `on_ground` | `true` or `false`. |
| `water_level` | How deep it is in water: 0 is dry, 1 the feet, 2 the waist, 3 the eyes. |
| `is_player`, `is_world` | Whether it is a player, or the map itself. |
| `breakable` | Whether damage can break it, like a crate or a window. |
| `charge`, `take_charge(count)` | The health a Health Station has left to give, 0 for anything else. `take_charge` removes up to `count` of it and returns how much it removed. |
| `is_valid()` | `true` while it exists. |
| `is_same_team(other)` | Whether two players are on the same team. |
| `push(vector)` | Pushes a player or monster. Also moves props, bodies and dropped weapons when the server has physics turned on for them. |
| `use(source)` | Presses a button or opens a door, as if the owner of `source` did it by hand. Returns `false` when they could not, for example when it is locked. |
| `trigger(source, mode)` | Sets off part of the map, such as a door, lift, light or sound. `mode` is `"toggle"`, `"on"` or `"off"`. This also works on locked doors, so prefer `use` to follow the mapper's rules. Returns `false` for anything that can't be set off. |

Use `==` to check whether two entities are the same one.

## Players

A player has everything above, and:

| Property or function | Description |
|----------------------|-------------|
| `role` | Their role, such as `"Traitor"`. |
| `credits`, `add_credits(count)` | Use a number below 0 to take credits, up to 100 either way. Returns how much they changed. |
| `max_health` | 1 to 250. You can change it. |
| `air` | Seconds until they start to drown, 12 at most with their head out of the water. You can change it, up to 120. |
| `ducking`, `speaking`, `view_angles` | |
| `is_down(button)`, `is_pressed(button)` | The same buttons as for a weapon. For `is_pressed` in equipment, set `think_interval = 0`. |
| `weapon_name` | The weapon in their hands, such as `"weapon_ak47"`. |
| `clip`, `ammo` | The ammo of that weapon. You can change both. `clip` is -1 for a weapon without a magazine. |
| `next_attack` | Seconds until that weapon can fire again. You can change it. |
| `fov` | Their zoom. 0 is none. You can change it. |
| `player_animation("attack")`, `muzzle_flash()` | What others see. Also `"reload"`. |
| `weapons()` | A list of the names of all their weapons. |
| `has_item(name)` | Whether they have a weapon or item. |
| `give_item(name)` | Gives any weapon or Lua equipment, or `ttt_armor`, `ttt_blastshield`, `ttt_disguiser`, `ttt_radar` or `ttt_lasersight`. Returns `false` when they have no room for it. |
| `remove_item(name)` | Takes a weapon or item away. |
| `give_weapon()` | Gives this script's own weapon and returns it. Returns `nil` when that slot is full. |
| `give_ammo(count)` | Ammo for the weapon in their hands. Returns how much fit. |

## Finding what is in the way

| Function | Description |
|----------|-------------|
| `trace.line(from, to, { ignore, hull, world_only })` | Draws an invisible line and tells you what it hits. `ignore` is an entity to pass through, usually the player. `hull` makes the line thicker: `"point"`, `"head"` or `"human"`. `world_only = true` looks only at the map. |
| `trace.contents(point)` | What is at a point: `"empty"`, `"solid"`, `"water"`, `"slime"`, `"lava"` or `"sky"`. |

`trace.line` returns a table:

| Value | Description |
|-------|-------------|
| `hit` | Whether it hit something. |
| `entity` | What it hit. |
| `position` | Where it stopped. |
| `normal` | The direction the surface faces. |
| `head` | Whether it hit a head. |
| `fraction` | How far it got, 0 to 1. |
| `start_solid` | Whether it started inside something. |

This finds the player someone is looking at:

```lua
local eye = weapon:eye_position()
local hit = trace.line(eye, eye + weapon:aim_direction() * 600, { ignore = weapon.owner })
if hit.entity and hit.entity.is_player then
	hit.entity:notify("Someone is looking at you.")
end
```

## Damage, bullets and fire

| Function | Description |
|----------|-------------|
| `damage.apply(source, target, amount, type)` | Hurts something. `type` is `bullet`, `slash`, `club`, `burn`, `shock`, `blast`, `energy` or `sonic`. |
| `damage.radius(source, center, amount, radius, type)` | Hurts everything around a point, like an explosion. |
| `damage.heal(target, amount)` | Heals up to the maximum health. |
| `damage.ignite(source, target, seconds, amount)` | Sets a player on fire. They take `amount` damage (2) twice a second. Returns `false` in water. |
| `bullets.fire(source, options)` | Fires bullets from anywhere, see below. |
| `flames.create(source, position, { count, radius, seconds })` | Starts a fire on the floor below a point. It spreads to wood and goes out in water. Up to 25 flames within 256 units, for 2.5 to 30 seconds (5). Returns how many flames it made. |

The options of `bullets.fire`:

| Option | Default | Description |
|--------|---------|-------------|
| `origin`, `direction` | from the source | Where the bullets start and where they go. |
| `shots` | `1` | Up to 32. |
| `damage` | `20` | Per bullet. |
| `spread` | | How far the bullets scatter. |
| `distance` | `4096` | Range in units. |
| `tracer` | `true` | `false` hides the bullets in flight. |
| `silenced` | the weapon's | Marks the shot as quiet for other scripts. |

## Effects

Everyone nearby sees and hears these.

| Function | Description |
|----------|-------------|
| `effects.beam(from, to, { sprite, color, life, width, noise, brightness })` | A beam between two points. `noise` makes it jagged, like lightning. |
| `effects.sprite(position, { sprite, scale, brightness })` | A sprite. |
| `effects.explosion(position, { sprite, scale, silent, sparks })` | The look and sound of an explosion. Add `damage.radius` to hurt players. |
| `effects.smoke(position, { scale })` | A puff of smoke. |
| `effects.sparks(position)` | Sparks. |
| `effects.light(position, { color, radius, life, decay })` | A flash of light. It shrinks by `decay` units a second (200). Use `decay = 0` for a steady light. |
| `effects.sound(position or entity, sound, { volume, attenuation, pitch, channel })` | A sound. Loops need an entity. |
| `effects.stop_sound(entity, sound, { channel })` | Stops a sound. |

`life` is in seconds and `brightness` is 0 to 255. A color is `{ red, green, blue }`, 0 to 255 each.

## The round and the shop

| Function | Description |
|----------|-------------|
| `round.phase()` | `"waiting"`, `"preparing"`, `"active"` or `"over"`. |
| `round.map()` | The name of the map. |
| `weapons.all()` | All weapons made by this script. `owner` is `nil` for one on the ground. |
| `weapons.spawn(position, angles)` | Puts this script's weapon on the ground and returns it. Returns `nil` inside a wall or over a pit, when the map turned it off, or with 16 of them already on the ground. |
| `items.all()` | All items this script has placed. |
| `shop.all()` | The class names of everything that can be bought on this server. |
| `shop.info(name)` | A table about any weapon or item, or `nil` for an unknown name. |

`shop.info` returns:

| Value | Description |
|-------|-------------|
| `name`, `display_name` | The class name, and the name players see. Some display names look like `#TTT_ITEM_ARMOR`. `notify`, `show_text` and `show_page` translate these for each player. |
| `roles` | Who can buy it. `info.roles.Traitor` is `true` for a Traitor item. |
| `price` | In credits. |
| `limited` | `true` when it can be bought once per round. |
| `enabled` | `false` when the server or map turned it off. |
| `passive` | `true` for items like the radar that are never held. |
| `slot` | The slot of a weapon. |

`price`, `limited` and `enabled` are `nil` for things that are not for sale.

## Messages to a player's game

`net.send(target, name, ...)` runs `client.on_message` in the players' games. `target` is a player, a position (everyone nearby) or `"all"`. After the name you can send up to 8 numbers, texts, vectors or `true`/`false` values.

```lua
net.send(player, "healed", player.origin)
```

## Changing a player

Call these on a player, as in `player:set_speed(0.5, 3)`. They return `false` when the player is dead.

**Movement and actions**

| Function | Description |
|----------|-------------|
| `set_speed(factor, seconds)` | Walk slower or faster, 0.1 to 2 times the normal speed. |
| `set_gravity(factor, seconds)` | Below 1 they jump higher, above 1 lower. 0.1 to 4. |
| `set_visibility(alpha, seconds)` | How visible they and their weapon are, from 0 (invisible) to 255. |
| `root(seconds)` | Holds their feet in place. They can still look, duck and fire. |
| `freeze(seconds)` | Stops them completely, up to 10 seconds. |
| `press(button, seconds)` | Holds a button down for them, up to 10 seconds. `"attack"` fires their weapon. |
| `punch_view(angles)` | Kicks their view, up to 45 degrees each way. |
| `teleport_to(position, angles)` | Moves them. With `angles`, such as a `view_angles` you kept, they also face that way. Returns `false` when there is too little room. |
| `set_pusher(source)` | Credits the owner of `source` (your weapon, equipment, projectile or item) as if they had pushed the player. For the next 5 seconds, damage and death from a fall, a trap or anything else of the map count as theirs. Call it after `teleport_to` or when you throw a player somewhere dangerous. |
| `drop_weapon()` | Makes them drop the weapon in their hands. Returns `false` when it can't be dropped. |
| `clear_effects()` | Ends all effects on the player, including fire. |

Speed, gravity, visibility and root last up to 60 seconds. Calling a function again replaces its earlier effect. All effects end when the player dies or the round ends. The property `on_fire` tells you whether the player is burning.

**What they see and hear**

| Function | Description |
|----------|-------------|
| `notify(text, { color, background })` | A line in the message feed, up to 150 characters. The text can be translated, see "Translations". |
| `show_text(text)` | Text in the middle of the screen, up to 100 characters, without `%`. The text can be translated. |
| `blind(seconds, fade)` | A white screen like a flashbang's, up to 10 seconds. It then fades for `fade` seconds (1). |
| `fade_screen({ color, alpha, hold, fade })` | Covers the screen in a color. `hold` and `fade` are up to 15 seconds each. `alpha` is how strong it is, 0 to 255 (100). |
| `shake_screen(amplitude, seconds, frequency)` | Shakes the screen of a player on the ground. Up to 15 for `amplitude` and `seconds`. |
| `highlight(target, { color, seconds, through_walls })` | Makes another player glow for this player only. Lasts 10 seconds by default, up to 600. With `through_walls = false` it shows only while they are in view. `seconds = 0` ends it. |
| `show_marker(position, { icon, color, seconds, id })` | Marks a place on their screen, with the distance. It shows through walls for 10 seconds by default, up to 600. `icon` is a picture in `gfx/vgui/icons`. Give it an `id` from 1 to 255 to move or replace it later, and use `seconds = 0` to remove it. A player sees the 32 newest markers. |
| `listen_at(target, { range, volume, out_of_earshot, seconds })` | Lets them hear and read what is said near an entity or position, from anywhere on the map. `range` is 500 by default, up to 4096. `volume` is how loud voices are, 0 to 1, and 1 by default. With `out_of_earshot = true` a talker they already hear normally is not heard a second time that way. Lasts 60 seconds by default, up to 600. `seconds = 0` ends it. |
| `set_vision(options)` | Changes how they see the world, see below. |
| `show_page(options)`, `hide_page()` | Adds a page to their equipment menu, see "Pages in the Equipment Menu". |

Options of `set_vision`:

| Option | Default | Description |
|--------|---------|-------------|
| `brightness` | `1` | 0 to 16 times the normal brightness. |
| `light` | `0` | A light around the player that only they see. This is its radius, up to 1000. Use it to show what is in complete darkness. |
| `tint` | none | Colors the picture. |
| `noise` | `0` | Static over the picture, up to 1. |
| `fog` | `1` | How thick the map's fog is. 0 removes it, 4 is the most. |
| `smoke` | `1` | How thick grenade smoke is, 0 to 1. At 0.1 the player can see through a cloud. |
| `seconds` | `60` | Up to 600. 0 ends it. |

This is a simple pair of night vision goggles:

```lua
player:set_vision({ brightness = 2, light = 600, tint = { 120, 255, 120 }, noise = 0.2, seconds = 30 })
```

## Pages in the Equipment Menu

`player:show_page` adds a tab to a player's equipment menu (C). Weapons, equipment and events can all use it.

```lua
local function show(player, count)
	player:show_page({
		title = "Counter",
		icon = "icon_list",
		lines = {
			"You pressed it " .. count .. " times.",
			{ text = "This line is green.", color = { 120, 255, 120 } },
		},
		buttons = {
			{ text = "Press me", on_press = function(player) show(player, count + 1) end },
		},
	})
end
```

| Option | Default | Description |
|--------|---------|-------------|
| `title` | the script's name | The text of the tab, up to 24 characters. |
| `icon` | the script's icon | A picture in `gfx/vgui/icons`, without `.tga`. |
| `lines` | none | Up to 100 lines of 200 characters. Write `{ text, color }` for a colored one. |
| `buttons` | none | Up to 6 buttons: `{ text, on_press, enabled }`. The text can have 40 characters. `on_press(player)` runs on the server. `enabled = false` grays the button out. |

The title, each line and each button text can be translated, see "Translations". A translated line is written `{ "#TOKEN", values... }`, or `{ text = { "#TOKEN", values... }, color = ... }` with a color.

- Each script has one page per player. Call `show_page` again to change it, even while the menu is open.
- The page stays until you call `hide_page()`, the player dies or the next round begins. In equipment, call `hide_page()` in `on_remove`.
- A player can press a button at any time, so check in `on_press` that it is still allowed.
- A page holds about 4000 characters. Large pages take about a second to arrive.
- `show_page` returns `false` for dead players and bots, and when the player already has pages from four other scripts.

## Bodies

A dead player's body is an entity with the class `ttt_corpse`. You can get it from `trace.line`, `entities.find` or the `body_found` event.

| Property or function | Description |
|----------------------|-------------|
| `body.player` | Whose body it is, or `nil` when they have left or are only watching. |
| `body.found` | Whether someone has reported it. |
| `player:revive({ position, health })` | Brings a dead player back. Both options can be left out. |

This revives the player whose body you are looking at:

```lua
local eye = weapon:eye_position()
local hit = trace.line(eye, eye + weapon:aim_direction() * 80, { ignore = weapon.owner })
local dead = hit.entity and hit.entity.player
if dead and dead:revive({ health = 50 }) then
	dead:notify("You are back!")
end
```

A revived player:

- stands up at `position`, or where their body lies
- has `health` from 1 to 100 (100 by default)
- keeps their role, which is secret again, and the credits nobody took from their body
- starts with the basic equipment, while their old weapons stay on the floor and items they bought are gone

`revive` returns `false` when the player is alive, joined during the round or is a spectator, and when there is too little room. A team loses as soon as its last player dies, so revive players while a teammate is still alive.

## Projectiles

A projectile flies through the world until it hits something or its time runs out.

```lua
projectiles.create(weapon, {
	model = "models/w_hegrenade.mdl",
	velocity = weapon:aim_direction() * 700,
	movetype = "bounce",
	lifetime = 2,
	on_expire = function(projectile)
		effects.explosion(projectile.origin)
		damage.radius(projectile, projectile.origin, 80, 200, "blast")
	end,
})
```

| Option | Default | Description |
|--------|---------|-------------|
| `model` | required | A model or sprite from the definition or `precache`. |
| `velocity` | still | Direction and speed, up to 2000. |
| `origin` | the owner's gun | Where it starts. |
| `movetype` | `"fly"` | `"fly"` (straight ahead), `"toss"` (falls) or `"bounce"`. |
| `lifetime` | `10` | Seconds, up to 60. |
| `gravity` | `1` | How fast it falls, -2 to 2. |
| `friction` | `0.5` | How quickly it slows down on the ground, 0 to 1. |
| `size` | `0` | Width of the box used for collisions, up to 32. |
| `scale` | `1` | Size of the model or sprite, 0.05 to 5. |
| `brightness` | `0` | Makes a sprite glow, up to 255. |
| `think_interval` | `0.1` | Seconds between two calls of `on_think`. |

| Function | Runs |
|----------|------|
| `on_touch(projectile, other, normal)` | When it hits something. |
| `on_think(projectile)` | Every `think_interval` seconds. |
| `on_expire(projectile)` | When its lifetime is over. |
| `on_hit(projectile, victim, hit)`, `on_kill(projectile, victim, hit)` | When it hurts or kills another player. `projectile` is `nil` if it is already gone. |

For a bounce sound that gets quieter with each bounce, set the volume from how hard it hits: `math.abs(projectile.velocity:dot(normal))`.

## Placed Items

A placed item stays in the world, like a health station.

```lua
local item = items.place(weapon, {
	model = "models/filecabinet.mdl",
	how = "stick",
	health = 250,
})
if item then
	weapon:take_clip()
end
```

`items.place` returns `nil` when the item does not fit there.

| Option | Default | Description |
|--------|---------|-------------|
| `model` | required | A model from the definition or `precache`. The item is as big as its model. |
| `how` | `"throw"` | `"throw"` (falls to the floor), `"stick"` (on the floor, wall or ceiling the player looks at) or `"fixed"` (exactly at `origin`, even in the air). |
| `health` | `100` | Damage it can take, up to 10000. `0` makes it unbreakable. |
| `lifetime` | `0` | Seconds until it disappears, up to 3600. `0` is until the round ends. |
| `name`, `hint` | | Shown to a player who aims at it, up to 32 and 80 characters. `{use}` in the hint becomes the player's use key. Both can be translated, see "Translations". |
| `solid` | `true` | With `false`, players and bullets pass through it and its name is hidden. |
| `walk_through` | `false` | With `true`, players walk through it but shots still hit it, for something to stand in, such as a booth. A model with hitbox tracing is only hit on its hitboxes. Its `name` and `hint` show over a player who stands in it. |
| `scale` | `1` | Size of the model, 0.05 to 5. |
| `turn` | `0` | Degrees to turn the model. |
| `angles` | automatic | The exact angles of the model, as a vector. |
| `origin`, `direction` | the player's | Where it starts, and the direction to look for a surface. |
| `velocity` | a short throw | For `"throw"`, up to 2000. |
| `reach` | `96` | For `"stick"`: how far away the surface can be, up to 256. |
| `flat` | `false` | For `"stick"`: lays the bottom of the model against a wall or ceiling. `false` keeps it upright. |
| `use_held` | `false` | Runs `on_use` ten times a second while the use key is held. |
| `avoidable` | `false` | Damage the item does to a teammate costs no karma, as with C4 and tripmines: they could have kept away. |
| `think_interval` | `0.1` | Seconds between two calls of `on_think`, 0.05 to 10. |

Add these functions to the options to make the item do something:

| Function | Runs |
|----------|------|
| `on_use(item, player)` | When a player uses it. |
| `on_touch(item, other)` | When something touches it, up to ten times a second. |
| `on_think(item)` | Every `think_interval` seconds. |
| `on_land(item)` | When a thrown item first lies still. |
| `on_damage(item, attacker, amount)` | When it is hit. Return a new amount of damage, or `false` for none. |
| `on_destroy(item, attacker)` | When it breaks. Return `false` to hide the sparks. |
| `on_expire(item)` | When its `lifetime` is over. |
| `on_hit(item, victim, hit)`, `on_kill(item, victim, hit)` | When it hurts or kills another player. `item` is `nil` if it is already gone. |

`attacker` can be `nil`, and `attacker` and `other` can be things other than players. Check `is_player` first. Items on a door or lift move along with it.

## Controlling Projectiles and Items

Projectiles and placed items are entities with some extra abilities:

| Property or function | Description |
|----------------------|-------------|
| `owner` | The player who fired or placed it, or `nil` when they have left. |
| `state` | A table for anything you want to remember. |
| `velocity`, `angles`, `visible` | You can change these. |
| `health` | You can change it. Items only. |
| `movetype` | `"none"`, `"fly"`, `"toss"`, `"bounce"` or `"noclip"` (through walls). You can change it. |
| `gravity`, `friction`, `spin` | You can change these. `spin` is a vector of degrees per second. They have no effect on items moved by the server's physics. |
| `after(seconds, function(entity) ... end)` | Runs a function later, if it still exists. |
| `remove()` | Removes it from the world. |
| `move_to(origin, angles)` | Moves it. Returns `false` when there is a wall or player in the way. |
| `set_solid(solid)` | Whether players bump into an item. Returns `false` when a player stands in it. |
| `set_hint(hint)` | Changes the `hint` of an item, for example to show how much charge it has left. Without a hint, none is shown. |
| `attach_to(other, offset, turn)` | Makes it ride along with a player, door or other entity. `offset` is how far forward, left and up. With `turn = true` it turns along too. It falls off when `other` dies or disappears. |
| `detach()` | Lets go. For an item, call `set_solid(true)` afterwards to make it solid again. |
| `muzzle_flash()` | Lights it up like a shot. |

You can also control the model. Animations, joints, attachments and body groups are numbered from 0, as in a model viewer. `example_turret.lua` uses most of these.

| Property or function | Description |
|----------------------|-------------|
| `animate(animation, speed)` | Plays an animation by name or number, up to 7.5 times as fast. Returns how many seconds it takes. |
| `set_controller(joint, degrees)` | Turns a joint. Returns the angle it reached, since joints have limits. |
| `attachment(number)` | The position of a marked point on the model, such as a muzzle. |
| `set_bodygroup(group, part)` | Shows other parts of the model. |
| `skin` | The number of the texture set. You can change it. |
| `set_model(model)` | Changes the model. |
| `set_scale(scale)` | 0.05 to 5. |
| `fit_box()` | Updates the size of an item after an animation that changed its shape. |
| `set_look({ alpha, additive, glow, color })` | `alpha` below 255 makes it see-through, `additive` makes it look like light, and `glow` adds a glowing outline in `color`. Call it without options to go back to normal. |

`set_model`, `set_scale` and `fit_box` return `false` when a player would get stuck in the item.
