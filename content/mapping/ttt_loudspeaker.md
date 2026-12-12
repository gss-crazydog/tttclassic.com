# ttt_loudspeaker and ttt_loudspeaker_target

A point entity that relays players' voice chat: anyone talking within its pickup radius becomes additionally audible near a network of scattered point entities placed elsewhere on the map, PA-speaker style.

**Relay points** are where the relayed voice comes out. Set **ttt_loudspeaker**'s target to a targetname shared by one or more **ttt_loudspeaker_target** entities placed around the map. Every entity matching that targetname becomes a relay point. A plain **info_target** works as a relay point too, it always uses the loudspeaker's Volume and Speaker Radius. The loudspeaker itself only needs to be placed somewhere a talking player can walk into pickup range, its own position otherwise doesn't matter.

A listener within range of more than one active source at once hears all of them simultaneously.

| Property | Default | Description |
| --- | --- | --- |
| **Pickup Radius** (pickup_radius) | 256 | Distance in Hammer units around this entity within which a talking player gets relayed. The relayed volume fades out smoothly with distance, reaching silence at this radius. |
| **Speaker Radius** (speaker_radius) | 512 | Distance in Hammer units around each linked relay point within which listeners can hear the relayed voice. |
| **Volume** (volume) | 10 | Volume (0-10, 10 = loudest) of the relay points that don't set their own: every info_target, and each ttt_loudspeaker_target with an empty Volume. Fractional values are allowed. Distance falloff still applies on top of this. |
| **Target** (target) | - | Targetname shared by the relay point entities (ttt_loudspeaker_target, or info_target) this loudspeaker broadcasts to. |
| **Pickup Signal Target** (pickup_target) | - | Fired ON when this loudspeaker starts picking up a talking player within Pickup Radius, and OFF once it stops hearing anyone. Only fires while the loudspeaker itself is active. |

**Spawnflags**:

| Value | Default | Description |
| --- | --- | --- |
| **1** (Start Active) | Off | Relaying is active from map start rather than needing a trigger/Use input first. |

**ttt_loudspeaker_target**

A relay point of a ttt_loudspeaker. Give it the targetname in the loudspeaker's Target. One relay point can be shared by several loudspeakers, its own Volume and Radius then apply to all of them.

| Property | Default | Description |
| --- | --- | --- |
| **Volume** (volume) | empty | Volume (0-10, 10 = loudest) of the voice relayed here. Leave it empty to use the loudspeaker's Volume. 0 mutes this point. Fractional values are allowed. Distance falloff still applies on top of this. |
| **Radius** (radius) | 0 | Distance in Hammer units around this point within which listeners hear the relayed voice. 0 uses the loudspeaker's Speaker Radius. |
