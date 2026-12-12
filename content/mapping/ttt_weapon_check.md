# ttt_weapon_check

A logic entity that checks if the activating player is carrying (or, with Active Weapon Only, holding) a specific weapon or type of weapon. When triggered, it fires one of two outputs depending on the result. See the traitor tester example in the **ttt_logic_role** section to see how this can be attached to a trigger.

| Property | Default | Description |
| --- | --- | --- |
| **Check Type** (check_type) | Any Primary | The category of weapon to look for. Options: Any Primary, Any Secondary, Any Traitor/Detective Weapon, Any Grenade, Any Non-Spawn Weapon, or Specific Weapon Class. "Any Traitor/Detective Weapon" matches traitor/detective-only weapons like the USP or C4. "Any Non-Spawn Weapon" matches anything the player is carrying except the crowbar, unarmed, Magneto-Wrench, or DNA Scanner. Those four are excluded because every player either always carries them or receives them passively rather than by picking them up off the ground. |
| **Weapon Class** (weapon_class) | - | If Check Type is set to "Specific Weapon Class", this field must contain the exact classname of the weapon (e.g., weapon_deagle). |

**Spawnflags**:

| Value | Default | Description |
| --- | --- | --- |
| **Active Weapon Only** (1) | Off | Only the weapon the player is currently holding is checked, not everything they carry. For example, a detective-only door can use Specific Weapon Class with weapon_scanner, so a detective must put their gun away and hold the DNA Scanner to open it. With "Any Non-Spawn Weapon", it matches a player holding anything other than the crowbar, unarmed, Magneto-Wrench or DNA Scanner. |

**Outputs**:

| Output | Description |
| --- | --- |
| **On Found** (target_found) | The target to fire if the activating player has the specified weapon. |
| **On Not Found** (target_notfound) | The target to fire if the activating player does not have the specified weapon. |

*For stripping the matched weapon(s) instead of just checking for them, see **player_weaponstrip** in the "Stock Half-Life Entities (Modified by TTT)" category. It uses the same Check Type options, plus "All Weapons" and "Any Traitor/Detective Equipment".*
