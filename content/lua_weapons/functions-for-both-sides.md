# Functions for Both Sides

These work on the server and on the client.

| Function | Description |
|----------|-------------|
| `Vector(x, y, z)` | A position or direction. Has `x`, `y` and `z`, works with `+`, `-`, `*` and `/`, and has the functions `length()`, `length_squared()`, `length2d()`, `normalized()`, `dot(v)`, `cross(v)` and `distance(v)`. |
| `angle_vectors(angles)` | Turns angles into three directions: forward, right and up. |
| `vector_angles(direction)` | Turns a direction into the angles that look along it, the opposite of `angle_vectors`. |
| `setting(name, default)` | A value that server admins can change, see "For Server Admins". |
| `sound_length(sound)` | How many seconds a sound lasts at normal pitch. |
| `time()` | The current time in seconds. Compare it with other times from the same side. |
| `print(...)` | Writes to the log, up to twice a second. |
| `SERVER`, `CLIENT` | `true` on that side. |

`after(seconds, function() ... end)` runs a function later, on the server. It is canceled when a new round begins.

You can also use Lua's own `math`, `string` and `table` functions.

To make a player or a model face something, subtract the two positions and pass the result to `vector_angles`. Models tilt the opposite way from a player's view, so put a minus in front of `x` for them:

```lua
local look = vector_angles(target.center - player.eye_position)
player:teleport_to(player.origin, look)

local turn = vector_angles(target.center - item.origin)
item.angles = Vector(-turn.x, turn.y, 0)
```

## Sounds

Functions that play a sound take these options:

| Option | Description |
|--------|-------------|
| `volume` | 0 to 1. |
| `attenuation` | How quickly the sound fades with distance. 0 is heard everywhere, 0.8 is normal, 4 is heard only up close. |
| `pitch` | 1 to 255. 100 is normal, higher numbers sound higher. |
| `channel` | `"weapon"`, `"voice"`, `"item"`, `"body"`, `"static"` or `"auto"`. |

**Who hears it.** Everyone close enough hears a sound. `volume` and `attenuation` set how far it carries. There are two functions, and the difference is how the sound gets to the player who holds the weapon:

- `weapon:play_sound(sound)` is for code that runs on both the server and the client. The holder's own game plays the sound at once, and the server sends it to everyone else. Inside `if SERVER`, or after `if CLIENT then return end`, the holder's game never runs the line, so the holder hears nothing.
- `effects.sound(source, sound)` is for code that runs on the server only. The server sends the sound to everyone, the holder too. `source` is where the sound comes from. It is an entity, which the sound follows, or a position.

```lua
if SERVER then
	-- Comes from the player who holds the weapon. Everyone nearby hears it.
	effects.sound(weapon.owner, "buttons/blip1.wav")
end
```

In `weapon:after` and in the hooks that run on the server only, `weapon:play_sound` reaches the holder too.

To play a sound for one player only, send them a message with `net.send` and call `fx.sound` in `on_message`.

On most channels an entity plays one sound at a time, and a new sound replaces the old one. Use `"static"` or `"auto"` to let sounds overlap. To stop a sound, name the channel you played it on.

Without a `channel`, `weapon:play_sound` uses `"weapon"`. `effects.sound` uses `"item"` on a player and `"body"` on anything else. Don't use `"body"` on a player, because their next footstep cuts the sound off.

**Loops.** Sounds made to loop, such as those in the `ambience` folder, play until you stop them. They also stop when their entity is gone, when the player dies, or when the weapon is put away. You can play a loop again at any time to change its volume or pitch:

```lua
on_think = function(weapon)
	if weapon:is_down("attack") then
		weapon.state.heat = math.min((weapon.state.heat or 0) + weapon.frame_time, 1)
		weapon:play_sound("ambience/alien_twow.wav", { pitch = 80 + weapon.state.heat * 100, channel = "static" })
	elseif weapon.state.heat then
		weapon.state.heat = nil
		weapon:stop_sound("ambience/alien_twow.wav", { channel = "static" })
	end
end,
```
