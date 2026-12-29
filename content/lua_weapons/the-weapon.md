# The Weapon

This is what you can do with the `weapon` that your hooks receive.

| Property | Description |
|----------|-------------|
| `owner` | The player who holds it. Server only. |
| `clip`, `ammo` | Bullets in the magazine, and bullets carried. |
| `state` | A table for anything you want to remember. The server and the client each have their own. |
| `predicted` | The shared values from `predicted` in the definition. |
| `next_primary_attack`, `next_secondary_attack` | Seconds until it can fire again. |
| `time_weapon_idle` | Seconds until the idle animation plays. Set it after you play an animation of your own. |
| `secondary_mode` | `true` while the second fire mode is on. You can change it. |
| `in_reload` | `true` during a reload. |
| `fov` | The zoom. 0 is none. |
| `frame_time` | Seconds since the last frame. Useful in `on_think`. |
| `name` | Its `weapon_name`. |

**Firing and ammo**

| Function | Description |
|----------|-------------|
| `shoot(options)` | Fires bullets with the values of `primary`. The options `shots`, `damage`, `cone`, `distance`, `bullet_type` and `recoil` replace single values, and `secondary = true` starts from `secondary`. Call `take_clip()` as well to use up ammo. |
| `take_clip(count)` | Uses up ammo, 1 by default. Returns `false` when there is too little. |
| `set_next_attack(seconds)` | Waits before either attack can be used again. |
| `recoil(amount)` | Kicks the view. |
| `consume(delay)` | Removes the weapon from the player, for things that are used up. |

**The player holding it**

| Function | Description |
|----------|-------------|
| `eye_position()`, `view_angles()`, `aim_direction()` | Where the player's eyes are and where they look. |
| `owner_velocity()`, `owner_on_ground()`, `owner_ducking()` | How the player moves. |
| `push_owner(vector)` | Pushes the player. |
| `is_down(button)` | `true` while a button is held: `attack`, `attack2`, `reload`, `use`, `jump`, `duck`, `forward`, `back`, `left` or `right`. |
| `is_pressed(button)` | `true` at the moment a button is pressed. |

**Looks and sounds**

| Function | Description |
|----------|-------------|
| `animate(number)` | Plays an animation of the view model. |
| `player_animation("attack")` | Plays the animation other players see. Also `"reload"`. |
| `muzzle_flash()` | Lights up the muzzle. |
| `play_sound(sound, { volume, attenuation, pitch, channel })` | Plays a sound, see "Sounds". |
| `stop_sound(sound, { channel })` | Stops a sound. |
| `empty_sound()` | Plays the click of an empty gun. |
| `set_look({ view_model, player_model, anim_ext, body })` | Changes how the weapon looks in the hands until it is put away. `body` picks which parts of the view model show. Call it on both the server and the client, outside of `if SERVER`. To keep the look, call it again in `on_deploy`, before `default_deploy()`. |
| `fire_event({ f1, f2, i1, i2, b1, b2 })` | Runs `client.on_event` for every player nearby, to draw effects. `f1` and `f2` are numbers up to 5000, `i1` and `i2` whole numbers up to 32767, `b1` and `b2` are `true` or `false`. |

**Other**

| Function | Description |
|----------|-------------|
| `random(low, high, salt)` | A random number that is the same on the server and the client. For a second number at the same moment, pass another `salt`, such as 1. |
| `after(seconds, function(weapon) ... end)` | Runs a function later, if the weapon still exists. Server only. |
| `is_valid()` | `true` while the weapon exists. |
| `default_deploy()`, `default_primary_attack()`, `default_secondary_attack()`, `default_reload()`, `default_idle()` | Do what the weapon normally does. Use them inside hooks. |
