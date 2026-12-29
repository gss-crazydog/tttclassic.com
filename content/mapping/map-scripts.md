# Map Scripts

A map can have scripts of its own. The mapper puts a `ttt_script` entity in the map, and it runs a function of the script each time something in the map triggers it. Scripts are written in Lua, with the functions of the [TTT Classic Lua Weapons](lua_weapons.html) guide.

1. Write `scripts/maps/<name>.lua`. Use lowercase letters, digits, `_` and `-` in the name, up to 40 characters.
2. Add a `ttt_script` to the map. Set **Script** to that name and **Function** to the function to run, `main` when empty.
3. Trigger it like any other entity, for example with a button or a `trigger_multiple`.

```lua
local visits = 0

return {
	precache = { sounds = { "buttons/bell1.wav" } },

	functions = {
		main = function(event)
			visits = visits + 1
			effects.sound(event.script.origin, "buttons/bell1.wav")
			if event.activator and event.activator.is_player then
				event.activator:show_text("Visitor number " .. visits)
			end
		end,
	},

	events = {
		round_prepare = function()
			visits = 0
		end,
	},
}
```

The file runs once, when the map loads, and returns a table with these parts. All are optional:

| Part | Description |
|------|-------------|
| `precache` | The models and sounds it uses, as for a weapon (see [The Definition](lua_weapons.html#the-definition)). |
| `functions` | What `ttt_script` entities can run. Several entities can run functions of the same script, and they share its variables. |
| `events` | See [Game Events](lua_weapons.html#game-events). |
| `filters` | See [Filters](lua_weapons.html#filters). |

Each function gets a table with these values:

| Value | Description |
|-------|-------------|
| `script` | The `ttt_script` that runs it. |
| `activator` | Who started it, usually the player. Can be `nil`. |
| `caller` | What triggered the `ttt_script`, for example the button. Can be `nil`. |
| `use_type` | `"toggle"`, `"on"`, `"off"` or `"set"`. |
| `value` | The number sent along with `"set"`, for example how far a `momentary_rot_button` has turned. |

Map scripts run on the server alone. They can use everything in [Server Functions](lua_weapons.html#server-functions), and:

| Function | Description |
|----------|-------------|
| `map.fire(target_name, source, mode)` | Triggers everything with that name, as a button with that target would. `mode` is `"toggle"` (the default), `"on"` or `"off"`. Returns how many entities it triggered. |
| `entity:trigger(source, mode)` | Triggers a single entity of any kind that has a name or is made of brushes. |

The `source` of a map script is one of these:

- `nil`: the map does it. Nobody gets the credit for a kill. Things start at the script's `ttt_script` and fly the way it is turned.
- A `ttt_script` of the map, such as `event.script`: the same, from where that one is.
- A player, such as `event.activator`: that player gets the credit and the karma.
- A projectile or placed item of the script.

Other things to know:

- Items a script places are removed when a new round begins. Place them in `round_prepare` to have them every round.
- A map can use up to 16 scripts.
- Server admins can turn map scripts off with `ttt_lua_map_scripts 0`.
- `ttt_lua_check <name>` checks a map script too. With `sv_cheats 1` and `ttt_lua_dev 1` on your own server, a script loads again when you save it.
- The server log says when a script or function is missing. Search it for `[Lua]`.
- Ship the script with your map, in the same `scripts/maps/` folder.

`ttt/scripts/examples/maps/example_vault.lua` is a vault that opens when three buttons are pressed in the right order.
