# ttt_footstep_override

A point entity that replaces the footstep sound(s) played for one material type on this map (e.g. give "metal" a themed clang instead of the default pl_metal*.wav set), or the sound players make while climbing a ladder. Place one entity per material (or Ladder) you want to override.

| Property | Default | Description |
| --- | --- | --- |
| **Material** (material) | Concrete | Which material type's footstep sound to override. Options: Concrete, Metal, Dirt, Vent, Grate, Tile, Slosh, Wood, Computer, Glass, Flesh, Snow, Gravel, Grass, Organic, or Ladder. |
| **Sound 1** (sound1) | - | Filepath to a custom .wav to play for this material's footsteps (or ladder-climbing sound, if Material is set to Ladder), e.g. player/custom_metal1.wav. Required. |
| **Sound 2** / **3** / **4** (sound2 / sound3 / sound4) | - | Optional additional variants. If more than one sound is set, footsteps randomly alternate between all of them, the same way the built-in footstep sounds do. |

If you place more than one ttt_footstep_override for the same material, the last one spawned wins.

To give individual ladders their own sound instead of one map-wide Ladder override, see the func_ladder and ttt_ladder_sound_group sections instead.
