# Hooks

Hooks go in the `hooks` table. A hook takes the place of what the weapon normally does. To keep the normal behavior and add to it, call the matching `weapon:default_...()` function:

```lua
hooks = {
	on_primary_attack = function(weapon)
		weapon:default_primary_attack()
		weapon:push_owner(weapon:aim_direction() * -100) -- push the player backwards
	end,
},
```

| Hook | Runs |
|------|------|
| `on_primary_attack(weapon)`, `on_secondary_attack(weapon)` | While the button is held and the weapon is ready to fire. |
| `on_reload(weapon)` | When the player presses reload. |
| `on_think(weapon)` | Every frame while the weapon is in the hands. |
| `on_weapon_idle(weapon)` | When the player has left the buttons alone for a while. |
| `on_deploy(weapon)` | When the weapon is drawn. Return `false` to stop it. |
| `can_holster(weapon)` | Before the weapon is put away. Return `false` to stop it. |
| `on_holster(weapon)` | When the weapon is put away. |
| `on_spawn(weapon)` | When the weapon is created. |

These run on the server:

| Hook | Runs |
|------|------|
| `can_pickup(weapon, player)` | Before a player picks it up. Return `false` to stop it. |
| `on_pickup(weapon)`, `on_drop(weapon, player)` | When it is picked up or dropped. |
| `on_hit(weapon, victim, hit)` | When it hurts another player. This includes its projectiles and placed items. |
| `on_kill(weapon, victim, hit)` | When it kills another player, in the same way. |
| `headshot_multiplier(weapon, victim, distance)` | For a headshot. Return how many times the damage it does, 0 to 20. |

`hit` has the values of `player_hurt` or `player_death`, listed in "Game Events".

To make something happen later, use `weapon:after(seconds, function(weapon) ... end)`.

## Server and client

Most hooks in the first table run in two places: on the server, and in the game of the player who holds the weapon. This makes the weapon respond instantly. Both have to reach the same result, so follow three rules:

1. **Share values that matter.** If a value decides whether or how the weapon fires, keep it in `weapon.predicted`.
2. **Use `weapon:random(low, high)` for random numbers.** It gives the same number in both places.
3. **Put server functions inside `if SERVER then`.** These are `projectiles`, `items`, `bullets`, `flames`, `damage`, `entities`, `effects`, `weapons`, `shop`, `round` and `net`.

```lua
on_secondary_attack = function(weapon)
	weapon:set_next_attack(1)
	if SERVER then
		damage.heal(weapon.owner, 5)
	end
end,
```

If a weapon stutters or jumps when you play on a distant server, check these rules first.
