# Example Weapons

The examples are in `ttt/scripts/examples/weapons/`. Each one is a working weapon that shows a few ideas, with comments that explain how it works. Start at the top, or pick the one closest to your idea.

To try an example, copy its file to `ttt/scripts/weapons/` and enter `changelevel`. Then use `ttt_give me` with the `weapon_name` from the file. Equipment goes in `ttt/scripts/equipment/` and has an `equipment_name`.

**Guns made only of settings**

| Script | Shows |
|--------|-------|
| `example_carbine.lua` | A simple gun. Start here. |
| `example_sights.lua` | A pistol with sights to look along. |
| `example_fire_modes.lua` | Switching between automatic fire and bursts. |
| `example_shotgun.lua` | Several pellets per shot, an alternate fire, and reloading one shell at a time. |

**First steps with hooks**

| Script | Shows |
|--------|-------|
| `example_burst_rifle.lua` | A scope, and headshots that hurt more from far away. |
| `example_melee.lua` | Finding what is in front of the player and hurting it. |
| `example_air_blast.lua` | A second attack with its own cooldown. |
| `example_recall.lua` | Remembering something, and doing something a second later. |
| `example_breaker.lua` | Changing damage with a filter. |
| `example_bounty_pistol.lua` | Reacting to hits, kills and found bodies. |

**Players**

| Script | Shows |
|--------|-------|
| `example_inspector.lua` | Reading what a player carries, and showing it on a page. |
| `example_revive.lua` | Using a body to bring a player back. |
| `example_tranquilizer.lua` | Slowing and stopping players. |
| `example_medic_gun.lua` | Healing players with a beam. |

**Projectiles and placed items**

| Script | Shows |
|--------|-------|
| `example_tagger.lua` | A simple projectile that makes players glow. |
| `example_cluster_bomb.lua` | Bombs that throw more bombs. |
| `example_spinner_grenade.lua` | A grenade that stops in the air, spins and fires bullets. |
| `example_medkit.lua` | A simple placed item that players use. Its texts are translated, with its own files in `ttt/resource/lua/`. |
| `example_cover.lua` | Placing objects to hide behind. |
| `example_alarm.lua` | A placed item that reacts to gunshots. |
| `example_mine.lua` | A mine that notices players and can be picked up. |
| `example_turret.lua` | A sentry gun with animations and moving parts. |

**Effects, sounds and the map**

| Script | Shows |
|--------|-------|
| `example_paint.lua` | Drawing effects in every player's game. |
| `example_body_finder.lua` | A looping sound that changes with distance. |
| `example_charge_rifle.lua` | A beam that charges up, and its own ammo type. |
| `example_flamethrower.lua` | Spraying fire. |
| `example_remote.lua` | Using doors and buttons from far away. |
| `effect_tester.lua` | Tries the effects on players and the world, one after the other. |

The equipment examples are in `ttt/scripts/examples/equipment/`:

| Script | Shows |
|--------|-------|
| `example_armor.lua` | Less damage from bullets. Start here. |
| `example_goggles.lua` | An item its owner turns on and off. |
| `example_scavenger.lua` | A reward for every kill. |
| `example_field_kit.lua` | A page in the equipment menu with buttons. |
| `example_long_ears.lua` | Hearing players talk from farther away. |
| `example_jump_boots.lua` | A second jump in the air, and softer landings. |
| `example_cloak.lua` | Hiding a player and silencing their steps. |
| `example_purchase_logger.lua` | A longer script: a page that lists what Traitors buy. |
