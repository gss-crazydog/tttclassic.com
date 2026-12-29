# func_pushable

A pushable physics object. Attach an Origin Brush to make it attachable to/carryable by the Magneto Wrench. TTT adds weight and custom push-sound support on top of the stock keyvalues (Hull Size, Friction, Buoyancy, Breakable spawnflag, and so on):

| Property | Default | Description |
| --- | --- | --- |
| **Weight** (weight) | 0 | Slows the player down when the object is picked up by the Magneto Wrench, proportional to the weight. A weight of 1000 slows the player to a minimum crawl speed. 0 = no slowdown. |
| **Custom Push Sound 0** / **1** / **2** (custom_pushsound0 / custom_pushsound1 / custom_pushsound2) | - | Optional custom .wav sounds to randomly play while being pushed. If any of these three slots are set, they completely replace the default random push sounds rather than adding to them. |
| **Target on Pickup** (pickup_target) | - | Fired when a player picks the object up with the Magneto Wrench, with that player as the activator. |
| **Target on Drop** (drop_target) | - | Fired when the Magneto Wrench lets go of the object, with the player who carried it as the activator: a drop by its carrier, or by a **ttt_force_drop**, a teleport, the carrier dying or walking too far away. It fires once the object is let go, before it lands. A new round puts the object back without firing it. |

**Spawnflags**: New flags alongside the stock set:

| Value | Default | Description |
| --- | --- | --- |
| **512** (Unbreakable during prep) | Off | Only matters when the Breakable (128) flag is set. The pushable takes no damage and cannot be set on fire during the preparation phase. Works the same as on **func_breakable**. |
| **8388608** (Require Line of Sight) | Off | Requires the player to have a clear line of sight to +use this entity. Off by default, so this entity can normally be +used through walls or other blocking geometry. |

func_pushable also inherits the stock Breakable base class's spawnobject list (what item drops if the pushable is destroyed). TTT replaced its dropdown contents with the TTT weapon roster instead of stock HL items, but the field itself works exactly as it does on any other Breakable-derived entity like **func_breakable**.
