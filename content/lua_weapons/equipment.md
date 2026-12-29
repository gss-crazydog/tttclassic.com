# Equipment

Equipment is something a player has. It works from the moment they get it until they die or the round ends. This one hurts whoever attacks its owner:

```lua
return {
	equipment_name = "equip_thorns",
	name = "Thorns",
	shop = { roles = { "traitor" }, description = "Whoever hurts you gets some of it back." },
	hooks = {
		on_damage_taken = function(equipment, hit)
			if hit.attacker and hit.attacker ~= equipment.owner then
				equipment:after(0, function()
					damage.apply(equipment, hit.attacker, hit.damage * 0.3, "shock")
				end)
			end
		end,
	},
}
```

| Key | Default | Description |
|-----|---------|-------------|
| `equipment_name` | required | `equip_` followed by lowercase letters, digits and `_`, up to 24 characters in all. |
| `name`, `icon`, `shop`, `precache`, `events`, `filters`, `client` | | The same as for a weapon. |
| `think_interval` | `0.1` | Seconds between two calls of `on_think`, up to 10. 0 is every frame. |
| `exclusive_group` | | A group name of your choice. A player has one item of a group at a time, and a new one replaces the old one. Use `"armor"` to share a group with the game's body armor and blast shield. |

The hooks of equipment all run on the server, so you can use every server function directly:

| Hook | Runs |
|------|------|
| `on_equip(equipment)` | When a player gets it, and after you edit the file. |
| `on_think(equipment)` | Every `think_interval` seconds. |
| `on_activate(equipment)` | When its owner presses the equipment key (N by default). |
| `on_damage_taken(equipment, hit)` | Before its owner is hurt. Return a new amount of damage, or `false` for none. |
| `on_damage_dealt(equipment, hit)` | Before its owner hurts another player. Return values work the same way. |
| `on_hit(equipment, victim, hit)`, `on_kill(equipment, victim, hit)` | When the equipment, or a projectile or item it made, hurts or kills another player. |
| `on_death(equipment, hit)` | When its owner dies. |
| `on_remove(equipment)` | When the equipment is taken away, its owner dies or the round ends. |

`hit` has the values of `player_hurt` in "Game Events". Its `damage` is what is left after armor. To do damage from a damage hook, use `equipment:after(0, ...)` as in the example.

| Property or function | Description |
|----------------------|-------------|
| `owner` | The player who has it. |
| `state` | A table for anything you want to remember. |
| `after(seconds, function(equipment) ... end)` | Runs a function later, if the player still has the equipment. |
| `remove()` | Takes it away from its owner. |
| `is_valid()` | `true` while the player has it. |

To make an item that its owner turns on and off:

```lua
on_activate = function(equipment)
	equipment.state.on = not equipment.state.on
	equipment.owner:notify(equipment.state.on and "Goggles on" or "Goggles off")
end,
```

These functions work with your script's own equipment:

| Function | Description |
|----------|-------------|
| `equipment.all()` | A list of everyone's. |
| `player:equipment()` | The one this player has, or `nil`. |
| `player:give_equipment()` | Gives it to the player and returns it. Returns `nil` when they already have it. |
