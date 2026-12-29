# Client Functions

Functions in the `client` table draw effects and play sounds in each player's game.

| Function | Runs |
|----------|------|
| `on_event(event)` | After `weapon:fire_event`. The event has the six values you sent, and `origin`, `forward`, `right` and `up` of the shooter. `muzzle` is the end of the gun as this player sees it, in first or third person. This is the first attachment of the view model or the player model. For a model without attachments, it is a point in front of the eyes. `is_local` is `true` for the shooter's own game. |
| `on_message(name, ...)` | After `net.send`. |

```lua
client = {
	on_event = function(event)
		local hit = trace.line(event.origin, event.origin + event.forward * 8192)
		fx.beam(event.muzzle, hit.position, { sprite = "sprites/laserbeam.spr", color = { 255, 120, 40 } })
		fx.sparks(hit.position)
	end,
},
```

Inside them you can use:

| Function | Description |
|----------|-------------|
| `trace.line(from, to)` | Returns `hit`, `fraction`, `position`, `normal` and `start_solid`. |
| `fx.beam(from, to, { sprite, color, life, width, noise, brightness, follow_muzzle })` | A beam between two points. With `follow_muzzle = true` in `on_event`, the beam starts at the end of the gun and stays on it while the player moves. `from` is then only used for a model without attachments. |
| `fx.sprite(position, { sprite, velocity, scale, brightness, life })` | A sprite that can move. |
| `fx.muzzle_flash(position, { scale })` | A gun's muzzle flash for one frame, like the Half-Life guns draw. Call it at `event.muzzle` in `on_event`. `scale` is 0.1 to 2 (0.2), and the Half-Life guns use 0.1 to 0.3. |
| `fx.particles(position, { sprite, color, opacity, size, count, radius, life, additive })` | `count` sprites (20, up to 60) that fly out up to `radius` units (150, up to 400), mostly sideways, grow to `size` (3), stay for `life` seconds (3, up to 30) and fade. Without a `sprite` they are the smoke grenade's puffs. `opacity` is 0 to 1 (0.5). `additive = true` makes them glow. All scripts share a budget of about 240 particles alive at once (`count` times `life` per call), and a call over it is skipped. For a cloud that lasts, send a `net.send` to everyone nearby every second or so and call this in `on_message`. |
| `fx.light(position, { color, radius, life, decay })` | A light. |
| `fx.mark(position, { sprite, normal, angle, size, color, life })` | A flat picture on a surface that slowly fades, like a footprint. `normal` comes from `trace.line` and is a floor by default. `angle` turns the picture. `size` is its width, up to 256 (16). `life` is up to 600 seconds (30). Use a white sprite with a transparent background, such as `sprites/gas_puff_01.spr`. |
| `fx.sparks(position)` | Sparks. |
| `fx.tracer(from, to)` | A bullet in flight. |
| `fx.sound(position, sound, { volume, attenuation, pitch })` | A sound at a place. |
| `fx.local_sound(sound, { volume, pitch })` | A sound that this player hears at the same volume anywhere. |

`fx.beam`, `fx.sprite` and `fx.mark` need a `sprite`. List it in `precache`. For looping sounds, use `weapon:play_sound` or `effects.sound`.
