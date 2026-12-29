# Server CVars: Game Mechanics

## Game Mechanics

| CVar | Default | Description |
| --- | --- | --- |
| **ttt_telefrag** | 1 | Allow telefrags (instant kill when teleporting into another player) with the Teleporter item. |
| **ttt_enable_backstabs** | 0 | Allow the knife to instantly kill a player when striking from behind. |
| **ttt_player_collision** | 1 | Allow players to physically collide with and block each other. |
| **ttt_no_nade_throw_during_prep** | 1 | Prevent players from throwing grenades, placing tripmines and firing the RPG during the preparation phase. |
| **ttt_dying_shot** | 0 | When a player is killed by a non-headshot bullet while aiming down sights, fire their currently held weapon one final time. Does not affect karma. |
| **ttt_ironsights_enabled** | 1 | Allow players to toggle aim-down-sights (ironsights) on supported weapons with secondary attack. |
| **ttt_newton_self_push** | 0 | Allow players to press reload with the Newton launcher to switch it to pushing themselves instead of what they hit. |
| **ttt_allow_client_looks** | 1 | Let players pick their own skin or player model for the built-in models. Only the player who picks them sees them. A look a map forces with ttt_playermodel always wins. 0 shows every player the model and skin the server chose. |
| **ttt_default_model_arctic, ttt_default_model_guerilla, ttt_default_model_leet, ttt_default_model_terror** | (empty) | Draw that built-in player model as another model for every player, a folder of models/player that players download. Only the look changes, the hitboxes and animations stay those of the built-in model, so the model must match it like a player's own pick. Empty keeps the built-in model. Read when a map loads. A look a map forces with ttt_playermodel always wins. |
| **ttt_default_skin_arctic, ttt_default_skin_guerilla, ttt_default_skin_leet, ttt_default_skin_terror** | (empty) | A skin for that built-in player model, a skin of the model it is drawn as. Empty is no skin. Read when a map loads. A player's own pick for the model still applies on top. |
| **ttt_jump_spread_scale** | 6.0 | Weapon spread multiplier while the player is airborne. 0 = no extra airborne spread. |
| **sv_allowbunnyhopping** | 0 | Allow bunny hopping. When 0, players are slowed down if they jump while going much faster than running speed. |
| **ttt_auto_bhop** | 0 | Players can hold jump to keep jumping, instead of pressing it for every jump. |
| **ttt_crowbar_pushforce** | 400 | Force (in game units) applied to players hit by the crowbar's push attack. |
| **ttt_crowbar_velocity_damage** | 0 | Extra crowbar damage multiplier based on how much faster the attacker's horizontal speed is than the target's. Damage is multiplied by 1 + (value * speed difference / sv_maxspeed), with the ratio clamped between 0 and 1. Equal speeds give no bonus (so 1.0 doubles damage when running at full speed into a stationary target). 0 = disabled. |
| **ttt_corpse_carrying** | 1 | Allow players to pick up and move corpses with the magneto-wrench. |
| **ttt_weapon_carrying** | 1 | Allow players to pick up and move weapons with the magneto-wrench. |
| **ttt_burn_kills_burn_bodies** | 1 | When a player dies to fire damage, set their corpse on fire immediately (as if ignited by a flaregun), destroying it once it burns out. |
| **ttt_damage_own_health_station** | 0 | Allow players to damage their own placed Health Station. |
| **ttt_damage_multiplier** | 1.0 | Multiplier applied to all damage players take, regardless of source (weapons, fire, fall, etc). 1.0 = normal, 2.0 = double damage, 0.5 = half damage. Does not affect damage flagged to always deal full damage (e.g. telefrags, the spectator chicken's peck attack). |
| **ttt_damage_knockback** | 1.0 | Scales how hard a hit shoves the player who was hit: the push away from a bullet or melee attacker, and the push of an explosion. 1.0 = normal, 0 = no knockback, 2.0 = twice as hard. From 0 to 5. Pushes from weapons that are made to push (the crowbar push and the Newton launcher) are not affected. |
| **ttt_damage_aimpunch** | 1.0 | Scales how far a hit kicks the view of the player who was hit. Shots go where the kicked view points, so this also moves their aim. 1.0 = normal, 0 = no aim punch, 2.0 = twice as far. From 0 to 5. Also scales the kick of a fall that does damage. |
| **ttt_damage_slowdown** | 1.0 | Scales how much a hit from another player slows the player who was hit. Normally a hit briefly drops them to about half speed. 1.0 = normal, 0 = no slowdown, 2.0 = a hit stops them. From 0 to 2. Newton launcher and fire hits never slow. |
| **ttt_smoke_gameplay_effects** | 0 | Enable smoke grenade gameplay effects: slows players standing in the cloud, blocks player identification through it and puts out any fire in it. |
| **ttt_low_hp_effects** | 0 | Low health effects. A living player at or under ttt_low_hp_threshold health gets a darker screen, muffled world sounds (the Water 1 room effect), and hears the voices of other players quieter and with an echo. Everything fades in and out and only affects the player who is low. |
| **ttt_low_hp_threshold** | 5 | Health at or under which ttt_low_hp_effects apply. |
| **ttt_lan_party_mode** | 0 | Hide role colors/names (Innocents and Traitors show as "Hidden"; hold the reveal key to check your own role. Detectives always see their real role, since it's already public), the round-start reveal popup, and the credits HUD; disable all special voice chat (traitor and detective) and the equipment/C4/radio UIs in favor of automatic behavior; hide traitor-exclusive weapon viewmodels; add a traitor-only ping and traitor-only radio menu options; disable the traitor reveal vote and admin force-reveal entirely, since traitors physically in the room must never be revealed to dead/spectating players. Intended for players physically in the same room, where normal role-hiding doesn't work. |

---

## Post-Round

| CVar | Default | Description |
| --- | --- | --- |
| **ttt_postround_ffa** | 0 | Enable a free-for-all deathmatch during the post-round phase. Karma and scores are not affected. |
| **ttt_postround_fall_damage** | 0 | Enable fall damage during the post-round free-for-all phase. |
