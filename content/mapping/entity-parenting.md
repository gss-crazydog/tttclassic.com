# Entity Parenting

## Generic Entity Parenting

Any entity can be attached to (parented to) another entity using the **Parent Entity** (parent) property, set to the targetname of the entity to follow. This property is added to every named entity in the game via TTT's shared Targetname base class, so it's available even on entities that don't otherwise have any TTT-specific fields.

> **EXTREMELY IMPORTANT**: The child entity and its parent must be positioned at the exact same point in the world, or the entity will be catapulted out of bounds when it attempts to attach.

- **Origin Brushes**: A point entity's position is just its origin, but a brush entity's position is determined by its Origin Brush, not its geometry. Therefore, any brush entity involved (parent or child) **must** have an Origin Brush, and it is that Origin Brush's position that must align with the other entity's origin.
- **Glass in a door** is the exception: a **func_breakable** whose parent is a door follows its own rules, see Breakables in Doors in the **func_breakable** section.

**ambient_generic**, **func_button**, and **func_rot_button** used to expose their own dedicated attachment field for this (called **Source Entity** / sourceentity) instead of using generic parenting. That field is now deprecated in favor of the generic **Parent Entity** property described above, and has been removed from the FGD, though the key is still recognized so existing maps that set it keep working unchanged. New maps should use **parent** on these entities, following the same same-origin rule above.

**func_pushable**'s carry-attachment behavior (being picked up by the Magneto Wrench) is a separate, unrelated mechanism, not a targetname-based attachment field, but it shares the same Origin Brush requirement above. See the **func_pushable** section for details.
