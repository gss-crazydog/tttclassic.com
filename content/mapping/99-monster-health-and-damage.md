# Monster Health and Damage

Every monster and turret (all **monster_*** entities, including **monster_turret**, **monster_miniturret**, and **monster_sentry**) takes its health and damage from the server's skill.cfg by default, so every monster of one type is identical. TTT adds four keyvalues to every one of them, and a matching set on **monstermaker** for the monsters it spawns:

| Where | Property | Description |
| --- | --- | --- |
| Any monster or turret | **Health** (health) | The monster's health. 0 uses the skill.cfg default. |
| Any monster or turret | **Damage Scale** (damagescale) | Multiplies all damage the monster deals. 1 is normal, 0.5 is half, 2 is double, 0 makes it harmless. |
| Any monster or turret | **Speed Scale** (speedscale) | Plays the monster's animations this much faster, so it walks, runs and attacks faster. 1 is normal, 1.5 is 50% faster, 2 is twice as fast. Limited to 0.1 to 4. |
| Any monster | **Hunt Players** (hunt) | With no enemy in sight, the monster goes after the nearest living player wherever they are, and always knows where that player is. Needs info_nodes to get around walls and to wander, without them it only goes where it can walk straight to. |
| **monstermaker** | **Children's Health** (childhealth) | Health given to each spawned monster. 0 uses the monster's default. |
| **monstermaker** | **Children's Damage Scale** (childdamagescale) | Damage Scale given to each spawned monster. |
| **monstermaker** | **Children's Speed Scale** (childspeedscale) | Speed Scale given to each spawned monster. |
| **monstermaker** | **Children Hunt Players** (childhunt) | Hunt Players given to each spawned monster. |

- The values come back every round, so a monster that was killed returns with the same settings.
- Damage Scale covers melee, bullets, projectiles, and special attacks, including turret bullets. It does not change how often a monster attacks, and it does not change damage players deal to monsters.
- Speed Scale works through the animation: a monster moves at the speed its walk or run animation covers ground, and its melee attacks land on animation events, so both speed up together. Scripted sequences still play at normal speed, and how fast it turns does not change.
- Any monster that cannot reach its enemy (on a roof, or out of reach) lets it go for five seconds and takes another enemy it can see, or stands its ground (a hunting monster wanders off instead), then tries again.

## Monster Nicknames

A monster can have a name that players see when it kills someone.

| Where | Property | Description |
| --- | --- | --- |
| Any monster or turret | **Nickname** (nickname) | The monster's name in body search and the round report. Empty means none. |
| **monstermaker** | **Children's Nicknames** (childnickname) | Nicknames for the spawned monsters, separated by semicolons (Steve;Bob;Alice). Each monster takes the next name, and the list starts over when it runs out, also at a round restart. One name gives every monster that name. |

- Body search of its victim reads "It appears Steve the Headcrab killed them." instead of "It appears a Headcrab killed them."
- The round report names it the same way: "Alice was stabbed by Steve the Headcrab" instead of "by a Headcrab". For a monster of a trap (a monstermaker named by a **ttt_damageowner**), the nickname takes the place of the trap's name in the line, beside the player who owns the trap.
- A kill by a monster's projectile (an alien grunt's hornet) names the monster that fired it.
- A nickname is cut to 31 bytes (fewer letters for accented or non-Latin text).
