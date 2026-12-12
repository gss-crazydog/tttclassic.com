# ttt_random_weapon

Spawns a random weapon from the available pool. Spawnflags let you configure what kinds of weapons are eligible to spawn. With no category flag set, any category can be picked. The Traitor Weapons and Detective Weapons flags pick from that role's shop weapons.

| Property | Default | Description |
| --- | --- | --- |
| **Extra Ammo Boxes** (spawn_ammo) | 0 | The number of extra ammo boxes to spawn alongside the weapon, matching the spawned weapon's ammo type. |

**Spawnflags**:

| Value | Default | Description |
| --- | --- | --- |
| **1** | Off | Sub-Machine Guns. |
| **2** | Off | Assault Rifles. |
| **4** | Off | Sniper Rifles. |
| **8** | Off | Shotguns. |
| **16** | Off | Light Machine Guns. |
| **32** | Off | Standard Pistols. |
| **64** | Off | Automatic Pistols. |
| **128** | Off | Magnum Pistols. |
| **256** | Off | Grenades. |
| **512** (Start Disabled) | Off | The spawner starts disabled. |
| **1024** | Off | Traitor Weapons: weapons the Traitor shop sells that do not otherwise spawn on the floor, such as the knife or the silenced pistol. Follows the server's equipment.cfg and the map's disabled equipment. |
| **2048** | Off | Detective Weapons: weapons the Detective shop sells that do not otherwise spawn on the floor, such as the UMP Prototype or the DNA Scanner. Follows the server's equipment.cfg and the map's disabled equipment. |
