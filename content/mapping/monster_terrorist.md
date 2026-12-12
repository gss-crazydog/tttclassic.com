# monster_terrorist

A stationary NPC that looks and dies like a real player. It never moves, attacks, or reacts to anything around it, but if a player shoots it, it takes the same hitgroup-based damage a player would (including the shooting weapon's own headshot multiplier), plays one of the same random death sounds, and picks a death animation the same way a player does (headshot, gutshot, or a forward/backward fall based on the direction it was shot from). It's meant for shooting-range or target-practice set pieces rather than combat encounters.

Its model is chosen randomly at spawn from the four base player skins (Arctic, Guerilla, Leet, Terrorist) and can't be set from the entity's properties. It never gibs, whatever the damage (explosions included), it always plays its normal death animation. Its blood uses the map's **ttt_blood** entity when there is one (spray color and wall/floor decals), the same way a player's blood does.
