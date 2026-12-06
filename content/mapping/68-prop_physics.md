# prop_physics

A physics prop: a studio model moved by the physics, with gravity, collisions, friction and bounce. Bullets, explosions and players push it, and it can be carried with the Magneto Wrench up to 200 kg. It goes back to where it was placed at the start of every round.

Many props share one model, each a body (submodel) of it, so hundreds of different props cost one model precache. **models/props/hlprops.mdl** holds the props of Half-Life. Without collision boxes (below) it collides as the box around the chosen body.

A model of your own works the same way: one body part whose bodies are the props. A prop's name (for Prop Name) is its submodel's name in the model. The converted props_1 to props_3 models also carry each prop's mass, material and collision boxes inside the model. A .txt file of the same name next to the model can name props and give or override them, one per line:

```
<body number> <name> [mass in kg, 0 = from its size or the model] [wood | metal | concrete] [minx miny minz maxx maxy maxz] ...
```

Lines starting with // are comments. The groups of six numbers are optional collision boxes in the model's space, at most 8. A prop with boxes collides as those boxes, turned with it, for players, other props, shots and thrown things, instead of as the box around the body: a tree blocks only at its trunk, and a stack of crates is each crate, so players can stand on the lower ones. For shots and thrown things the model needs as many bones and hitboxes as it has boxes (the converted props_1 to props_3 models have 8).

| Property | Default | Description |
| --- | --- | --- |
| **Model** (model) | models/props/hlprops.mdl | A model with one body part whose bodies are the props, named by their submodel names. A .txt file of the same name next to it can name the bodies and give each a mass, material and collision boxes. The path can be at most 31 characters (models/props/name.mdl leaves 14 for the name), a prop with a longer one is removed. |
| **Prop (Body)** (body) | can | Which prop of the model. The names are those of models/props/hlprops.mdl, for another model use Prop Name or the body number. |
| **Prop Name** (propname) | - | A body by its name (its submodel's name in the model, or the model's .txt file). When set it is used instead of Body. |
| **Mass (kg)** (mass) | - | Empty or 0 takes the model's or the .txt file's mass, or else one from the size of the box. |
| **Friction** (friction) | 0.5 | 0 is ice, 1 is rubber. |
| **Bounce** (elasticity) | 0.25 | 0 stops dead, 1 bounces back at full speed. |
| **Material** (material) | From the model or .txt file | Impact sounds: Wood, Metal or Concrete. Empty takes the model's or the .txt file's material, else wood. |

**Spawnflags**:

| Value | Default | Description |
| --- | --- | --- |
| **1** (Start asleep) | Off | It does not fall or settle at the start, it stays exactly where it was placed until something touches or hits it. |
| **2** (Frozen until damaged) | Off | It does not move at all until it is shot, caught in a blast or picked up with the Magneto Wrench. |
| **4** (No Magneto Wrench carry) | Off | The Magneto Wrench cannot pick it up. |
| **8** (Not solid) | Off | Players and shots pass through it, and it touches no triggers. It still falls and lands on the world and other props. |
| **16** (Fixed in place) | Off | It stays where it is until triggered. Triggering it switches its physics on and off (on lets it move, off holds it where it is then, and the Magneto Wrench lets go of it). |

**Inputs**:

| Input | Description |
| --- | --- |
| Trigger (target it) | Switches its physics on and off, see Fixed in place. An on or off trigger state sets it, a toggle switches it. |
