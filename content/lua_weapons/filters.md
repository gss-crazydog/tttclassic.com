# Filters

Functions in the `filters` table run on the server **before** something happens, so they can change it or stop it. Weapons and equipment can both have them.

Filters run for every player and every weapon, so start by checking that it is one you care about:

```lua
filters = {
	damage = function(hit)
		if hit.weapon == "weapon_my_rifle" and hit.target.is_player then
			hit.damage = hit.damage * 0.5
		end
	end,
},
```

- To change something, write a value marked with `*` in the table below.
- To stop it, return `false`.

| Filter | Runs before | Values |
|--------|-------------|--------|
| `damage` | Something is hurt. The headshot bonus is already counted. | `target`, `attacker`, `source`, `weapon`, `type`, `damage`* |
| `hit` | A bullet or blow lands on a player or monster. | Those of `damage`, and `position`, `direction`, `head`* |
| `bullets` | A gun or script fires. | `shooter`, `source`, `weapon`, `origin`, `direction`, `shots`, `silenced`, `damage`*, `distance`* |
| `explosion` | An explosion does its damage. | `attacker`, `source`, `weapon`, `type`, `position`, `damage`*, `radius`* |
| `speed` | A player moves. Runs every frame. | `player`, `speed`* |
| `slowdown` | A hit slows a player down. `false` keeps their full speed. | `player`, `attacker`, `speed`* (the share of speed left, 0 to 1) |
| `voice_range` | A player hears another one talk or reads their chat. | `listener`, `talker`, `distance`* (0 is unlimited), `walls`* (how well the voice gets through walls) |
| `sound` | The server plays a sound. | `entity`, `sound`, `volume`*, `attenuation`*, `pitch`* |
| `footstep` | Others hear a player's step. | `player`, `volume`* |
| `pickup` | A player picks something up. Can run many times while they stand on it. | `player`, `entity`, `item` |
| `drop` | A player drops a weapon. | `player`, `item` |
| `use` | A player presses use on something. | `player`, `entity` |
| `heal` | A player gets health. | `player`, `amount`* |
| `purchase` | A player buys something, and when the shop checks what they can buy. | `player`, `item`, `price` |
| `credits` | A player gets credits. | `player`, `amount`* |
| `blind` | A flashbang or script blinds a player. | `player`, `attacker`, `seconds`*, `fade`* |
| `chat` | A player writes in the chat. | `player`, `text`, `team` |
| `radar` | A radar shows someone. `false` hides them from it. | `player`, `target`, `position`* |
| `target_info` | A player aims at another one and sees their name. `false` hides the name and health. | `player`, `target`, `name`* (up to 31 characters) |

- `attacker`, `source`, `weapon` and `entity` can be `nil`.
- When several scripts have the same filter, they run in turn and each sees the changes of the one before. The first `false` stops it.
- To do damage, fire or place something from a filter, do it right afterwards with `after(0, function() ... end)`.
- To count or watch things, use an event. Each event runs once.
