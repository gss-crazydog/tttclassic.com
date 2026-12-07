# Weapons, Ammo & Item Spawning

Weapons, ammo packs, and equipment are placed directly by their own entity classname (e.g. **weapon_deagle**, **weapon_c4**, **ammo_9mmclip**). Search for weapon_ or ammo_ in the entity list to see the full set available. Every one of these spawner entities shares the same Spawnflags, added by TTT's shared Weapon base class:

| Value | Default | Description |
| --- | --- | --- |
| **1** (Start Disabled) | Off | The spawner starts disabled and won't spawn its item until enabled. |
| **256** (Absolute Position, don't fall/settle) | Off | Spawns the item exactly at its placed origin/angles instead of falling and settling flat on the floor beneath it. |

> **Note:** The old **ttt_item** entity (which spawned an item chosen from a single dropdown) has been replaced by placing the specific weapon_*/ammo_* entity directly. Maps that already use it still work.

For random/pooled spawns instead of a fixed weapon or ammo type, see **ttt_random_weapon** and **ttt_random_ammo**, documented individually later in this category.

---

## Available Weapon & Ammo Classnames

| Classname | Display Name |
| --- | --- |
| **weapon_glock** | Glock |
| **weapon_usp** | Silenced Pistol (Traitor) |
| **weapon_fiveseven** | Pistol |
| **weapon_p228** | P228 |
| **weapon_elite** | Dual Elites |
| **weapon_single_elite** | Single Elite |
| **weapon_deagle** | Deagle |
| **weapon_python** | S&W 500 (Detective) |
| **weapon_9mmAR** | SMG |
| **weapon_mac10** | MAC10 |
| **weapon_tmp** | Silent Fox (Traitor) |
| **weapon_mp5navy** | MP5 |
| **weapon_ump** | UMP45 |
| **weapon_p90** | FN P90 (Detective) |
| **weapon_m16** | M4A1 / M16 |
| **weapon_m4a1** | Silenced M4A1 (Traitor) |
| **weapon_ak47** | AK47 (Traitor) |
| **weapon_aug** | AUG |
| **weapon_famas** | Famas |
| **weapon_galil** | Galil |
| **weapon_sg552** | SG 552 |
| **weapon_scout** | Rifle |
| **weapon_awp** | Silenced AWP (Traitor) |
| **weapon_g3sg1** | G3SG1 |
| **weapon_sg550** | SG 550 |
| **weapon_xm1014** | Shotgun |
| **weapon_m3** | Pump Shotgun |
| **weapon_m249** | H.U.G.E-249 |
| **weapon_handgrenade** | Grenade (Traitor) |
| **weapon_flashbang** | Flashbang |
| **weapon_smokegrenade** | Smoke Grenade (also sold to Traitors) |
| **weapon_firenade** | Incendiary Grenade |
| **weapon_decoygrenade** | Decoy Grenade |
| **weapon_discombobulator** | Discombobulator |
| **weapon_crowbar** | Crowbar |
| **weapon_knife** | Knife (Traitor) |
| **weapon_magwrench** | Magneto-Wrench |
| **weapon_tripmine** | Tripmine |
| **weapon_ricodisc** | Disc |
| **weapon_c4** | C4 (Traitor) |
| **weapon_suicidebomb** | Suicide Bomb (Traitor) |
| **weapon_stungun** | UMP Prototype (Detective) |
| **weapon_flaregun** | Flaregun (Traitor) |
| **weapon_newton** | Newton Launcher (Traitor) |
| **weapon_teleport** | Teleporter (Traitor/Detective) |
| **weapon_scanner** | DNA Scanner (Detective) |
| **weapon_binoculars** | Binoculars (Detective) |
| **weapon_viz** | Visualizer (Detective) |
| **weapon_decoy** | Decoy (Traitor) |
| **weapon_defuser** | Defuser (Detective) |
| **weapon_health_station** | Health Station (Detective) |
| **weapon_radio** | Radio (Traitor) |
| **ammo_9mmclip** | 9mm Ammo |
| **ammo_smg** | SMG Ammo |
| **ammo_buckshot** | Shotgun Ammo |
| **ammo_357** | Deagle Ammo |
| **ammo_762** | Rifle Ammo |

None of these classnames have any keyvalues beyond the shared Spawnflags above. Their appearance and behavior are fixed by the classname itself. For a spawner that picks its item randomly at runtime, use **ttt_random_weapon** or **ttt_random_ammo** instead.
