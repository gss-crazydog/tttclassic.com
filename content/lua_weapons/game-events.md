# Game Events

Functions in the `events` table run on the server after something happens in the game. They work for the whole game, even while nobody has your weapon.

```lua
events = {
	player_death = function(event)
		print(event.player.name, "died of", event.type)
	end,
	round_start = function()
		for _, weapon in ipairs(weapons.all()) do -- every weapon made by this script
			weapon.state.kills = 0
		end
	end,
},
```

| Event | When | Values |
|-------|------|--------|
| `round_prepare()` | A new round begins and everyone has spawned. | |
| `round_start()` | The roles are given out. | |
| `round_end(event)` | The round is over. | `winner` (`"Traitor"`, `"Innocent"` or `nil`), `time_ran_out` |
| `player_spawn(event)` | A player spawns. At the start of a round this comes before `round_prepare`. | `player` |
| `player_hurt(event)` | A player is hurt. | `player`, `attacker`, `weapon`, `damage`, `type`, `headshot` |
| `player_death(event)` | A player dies. | `player`, `attacker`, `weapon`, `type`, `headshot` |
| `body_found(event)` | A body is found. | `player` (who found it), `victim`, `body` |
| `purchase(event)` | A player buys something. | `player`, `item` (its class name) |
| `bomb_armed(event)`, `bomb_defused(event)` | A C4 is armed or defused. | `player`, `bomb` |

- A **class name** is the name the game uses for a thing, such as `"weapon_ak47"`. `weapon` and `item` are class names.
- `type` is `bullet`, `blast`, `burn`, `fall`, `drown`, `crush`, `slash`, `club`, `shock`, `sonic`, `energy` or `other`.
- `attacker` is `nil` for things like a fall, and is the player themselves when they caused it.
- Any of the values can be `nil`, for example when a player has left. Check before you use one: `if event.attacker then`.
- Variables at the top of your script keep their values from round to round. Reset them in `round_prepare`.
