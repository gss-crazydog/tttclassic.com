# cycler

A standard model display entity, normally used for animation testing. Stock **cycler** has no spawnflags at all. TTT adds three, making it useful as a purely decorative prop as well. TTT also makes the stock **scale** keyvalue actually resize the model in-game (in stock Half-Life it's parsed but has no visible effect on studio models):

**Keyvalues**:

| Property | Default | Description |
| --- | --- | --- |
| **Scale** (scale) | 1.0 | Uniformly scales the model and its collision box. 1.0 is normal size. |

**Spawnflags**:

| Value | Default | Description |
| --- | --- | --- |
| **1** (No Collision) | Off | The entity becomes non-solid. Players and projectiles pass through it. |
| **2** (Invulnerable, No Hitbox) | Off | The entity cannot be hit or damaged. Suppresses the blood/impact effects that would otherwise appear when players shoot it. |
| **8** (Disable Use) | Off | Players can no longer +use the entity to toggle its animation. |
