# player_weaponstrip

A stock logic entity that strips weapons from the activating player. Stock **player_weaponstrip** has no keyvalues at all (it just strips everything). TTT adds the same weapon-type filtering used by **ttt_weapon_check**, plus an option to drop the stripped weapons as a pickup instead of destroying them:

| Property | Default | Description |
| --- | --- | --- |
| **Check Type** (check_type) | All Weapons | Which of the activating player's weapons to strip. Options: All Weapons, Any Primary, Any Secondary, Any Traitor/Detective Weapon, Any Traitor/Detective Equipment, Any Grenade, Any Non-Spawn Weapon, or Specific Weapon Class. "Any Traitor/Detective Weapon" matches traitor/detective-only weapons like the USP or C4; "Any Traitor/Detective Equipment" matches non-weapon equipment like the radio, binoculars, or health station instead. "Any Non-Spawn Weapon" strips everything except the crowbar, unarmed, Magneto-Wrench, and DNA Scanner. |
| **Weapon Class** (weapon_class) | - | If Check Type is set to "Specific Weapon Class", this field must contain the exact classname of the weapon to strip (e.g., weapon_glock). |
| **Teleport Target** (teleport_target) | - | If set, stripped weapons are moved to this entity's location as a pickup-able weapon box instead of being destroyed. |

See **ttt_weapon_check** in the "Traitor & Role Logic" category for the read-only equivalent (checks for a weapon without removing it).
