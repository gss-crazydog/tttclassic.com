# ttt_ladder_sound_group

A point entity that defines a set of ladder-climbing sounds, for use by one or more func_ladder entities (see the func_ladder section). Give a func_ladder a Sound Group value greater than 0, then place one ttt_ladder_sound_group with a matching Group value to supply its sounds. Multiple func_ladder entities can share one group, and one map can define several groups for different ladders to sound different from each other.

| Property | Default | Description |
| --- | --- | --- |
| **Group** (group) | 0 | The func_ladder Sound Group value this entity provides sounds for. Must be greater than 0. |
| **Sound 1** (sound1) | - | Filepath to a custom .wav to play while climbing ladders in this group, e.g. player/custom_ladder1.wav. Required for the group to take effect. |
| **Sound 2** / **3** / **4** (sound2 / sound3 / sound4) | - | Optional additional variants. If more than one sound is set, the climbing sound randomly alternates between all of them, the same way the built-in ladder sounds do. |

If you place more than one ttt_ladder_sound_group for the same Group value, the last one spawned wins.
