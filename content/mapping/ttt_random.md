# ttt_random

A point entity that, when triggered, randomly selects one of its targets to fire based on a weighted probability. This is useful for creating random events.

It functions like a **multi_manager**, but instead of firing all targets on a timeline, it fires just one. You define targets and their weights by adding new key/value pairs to the entity in Hammer.

- **Key/Value Pairs**: Add properties where the "key" is the targetname of an entity you want to trigger, and the "value" is its weight (a number from 0.0 to 1.0).
- **Weights**: All weights should be positive numbers. For correct probability, all weights should add up to 1.0. If they do not, a warning will be printed in the server console.
- **Up to 32 targets**. As with **multi_manager**, a target can be listed more than once by adding #1, #2, ... to its key.
- **Spawnflags**:  [list]
- **1** (Fire Once): The entity will fire one time and then disable itself.

[/list]

**Example:**
To make an entity that has a 25% chance to fire event_a and a 75% chance to fire event_b, you would add two properties to your **ttt_random** entity:

- event_a : 0.25
- event_b : 0.75
