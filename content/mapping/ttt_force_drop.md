# ttt_force_drop

A point entity that makes the Magneto Wrench let go. Triggered by a living player, usually from a **trigger_multiple** they walk into, it drops what they carry. Triggered by anything else (an object, a corpse, a dead player), it does nothing. An object that would be left inside a wall goes back to where it was picked up, as one dropped where it cannot land does after 3 seconds.

It has no keyvalues of its own besides its name.

**Example**, a portal objects cannot be carried through:

1. Make a **ttt_force_drop** named portal_drop.
2. Put a **trigger_multiple** (players only, the default) right in front of the portal's **trigger_teleport**, with Target portal_drop.

Make the trigger about 8 units deep. A thinner one can be touched in the same frame as the portal, and the portal may go first.
