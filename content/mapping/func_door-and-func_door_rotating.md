# func_door & func_door_rotating

Standard sliding and rotating doors. Both share the same Door base class in the FGD, so both get the same TTT additions on top of their stock keyvalues (Speed, Move/Stop Sound, Locked/Unlocked Sound & Sentence, Health, and so on):

| Property | Default | Description |
| --- | --- | --- |
| **Custom Move Sound** (custom_movesnd) | - | Filepath to a custom .wav sound to play while moving. Overrides Move Sound if set (e.g. plats/ttrain1.wav). |
| **Custom Stop Sound** (custom_stopsnd) | - | Filepath to a custom .wav sound to play when stopping. Overrides Stop Sound if set. |
| **Custom Close Sound** (custom_closesnd) | - | Filepath to a custom .wav sound to play while closing, in place of the move sound (which then only plays while opening). For separate open and close sounds. |
| **Custom Locked Sound** (custom_locked_sound) | - | Filepath to a custom .wav sound to play when locked. Overrides Locked Sound if set. |
| **Custom Unlocked Sound** (custom_unlocked_sound) | - | Filepath to a custom .wav sound to play when unlocked. Overrides Unlocked Sound if set. |

**Used on and off**: a door used on (a **trigger_relay** with Trigger State On) only opens, and used off only closes. Either does nothing when the door is already there or on its way. A toggle (every other trigger) works as in stock.

**Outputs**: Replaces stock's single Target/Fire-on-Close pair with four distinct hooks:

| Output | Description |
| --- | --- |
| **Fire on Open** (OnOpen) | Fired when the door starts moving to its open position. |
| **Fire on Close** (OnClose) | Fired when the door starts moving to its closed position. |
| **Fire on Fully Open** (OnFullyOpen) | Fired when the door finishes moving to its open position. |
| **Fire on Fully Closed** (OnFullyClosed) | Fired when the door finishes moving to its closed position. |

**(DEPRECATED) Keyvalues**: The old Target/Fire-on-Close pair the outputs above replaced. Still functional for existing maps, but new maps should use the outputs instead:

| Property | Default | Description |
| --- | --- | --- |
| **(DEPRECATED) Target** (target) | - | Deprecated, use Fire on Open instead. |
| **(DEPRECATED) Fire on Close** (netname) | - | Deprecated, use Fire on Close instead. |

**Spawnflags**: Four new flags alongside the stock set:

| Value | Default | Description |
| --- | --- | --- |
| **1024** (Don't Reverse When Blocked) | Off | Normally a blocked door reverses direction on the next touch. This flag disables that, so a blocked door will continue trying to reach it's destination, pushing and damaging entities (if damage is nonzero). |
| **4096** (Interruptible) | Off | Being used while it moves turns the door back, instead of doing nothing until it stops. Used on it only turns back to open, used off only to close, so a plate that opens the door when stepped on can close it again when stepped off early. |
| **8192** (Opens On Touch When Named) | Off | A door with a Name normally opens only when triggered. With this flag it also opens for a player who walks into it, for example a door named for the glass in it (see **func_breakable**). Doors that share the Name open together. |
| **8388608** (Require Line of Sight) | Off | Requires the player to have a clear line of sight to +use this entity. Off by default, so this entity can normally be +used through walls or other blocking geometry. |
