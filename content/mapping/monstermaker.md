# monstermaker

A point entity that spawns monsters. TTT extends the standard monstermaker (Monster Type, Number of Monsters, Frequency, Max live children, and its stock spawnflags) with seven additional keyvalues and two additional spawnflags.

Its Monster Type can also name a custom monster definition (scripts/monsters/<name>.vdf), see the Custom Monsters section.

**Keyvalues**:

| Property | Default | Description |
| --- | --- | --- |
| **Children's Health** (childhealth) | 0 | Health given to each spawned monster. 0 uses the monster's default from skill.cfg. See the Monster Health and Damage section. |
| **Children's Damage Scale** (childdamagescale) | 1 | Multiplies all damage dealt by each spawned monster. |
| **Children's Speed Scale** (childspeedscale) | 1 | Speed Scale given to each spawned monster: its animations play this much faster, so it moves and attacks faster. |
| **Children Hunt Players** (childhunt) | No | Hunt Players given to each spawned monster: with no enemy in sight it goes after the nearest living player wherever they are. |
| **Children's Nicknames** (childnickname) | - | Nicknames given to the spawned monsters, separated by semicolons (Steve;Bob;Alice), shown in body search and the round report when one kills someone. Each monster takes the next name, and the list starts over when it runs out. See the Monster Nicknames section. |
| **Children's TriggerTarget** (TriggerTarget) | - | Given to each spawned monster: the event it triggers when the Children's Trigger Condition is met. Each monster triggers it once. |
| **Children's Trigger Condition** (TriggerCondition) | No Trigger | Given to each spawned monster: the condition under which it triggers its TriggerTarget, the same choices as on any monster. Use Death to fire a target each time one of them dies. |

**Spawnflags**:

| Value | Default | Description |
| --- | --- | --- |
| **16** (Reset on Exhaust) | Off | When the monster count runs out, the maker pauses and resets its count back to the original value instead of disabling itself permanently. The Use handler is preserved, so the maker can be re-triggered to spawn another full batch. |
| **32** (Ignore Dead Children) | Off | When Number of Monsters is greater than 1, a dead child fades out over a few seconds instead of being removed immediately, and while fading it still occupies the maker's spawn-check area. Normally this blocks a new spawn until the corpse finishes fading. With this flag set, dead children are ignored by that check, so a new monster can spawn as soon as the old one dies. |
