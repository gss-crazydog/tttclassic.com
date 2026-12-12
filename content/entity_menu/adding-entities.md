# Adding Entities

When an entity is added, it is placed on the ground directly beneath the player. A colored beam of light, or "marker," will appear to visualize where the entity will spawn when the map loads.

![Placed entities show as colored markers while the Entity Editor menu is open.](images/entity_menu/20260623002554_1.jpg)

The color of the marker comes from the entity's classname:

- **Yellow**: Player Spawn (**info_player_deathmatch**) or Chicken Spawn (**ttt_chicken_spawn**)
- **Red**: a classname with "weapon" in it. That is every weapon, the equipment that is a weapon too (such as **weapon_decoy** and **weapon_health_station**) and **ttt_random_weapon**.
- **Green**: a classname with "ammo" in it, including **ttt_random_ammo**
- **Blue**: any other classname, such as an entity created by name in the Advanced Editor

## Add Entity Menu

This menu categorizes the different types of entities you can create.

- **Spawnpoint**: Places a TTT player spawn marker. The spawn point will face the same direction as the player.
- **Item Spawner**: Opens a sub-menu for placing specific weapons, ammo, and equipment.
- **Random Weapon**: Places a **ttt_random_weapon** spawner, which will spawn a random weapon at that location each round.
- **Random Ammo**: Places a **ttt_random_ammo** spawner, which will spawn a random ammo type at that location each round.
- **Chicken Spawn**: Places a **ttt_chicken_spawn** marker, where spectators can spawn as a chicken.
