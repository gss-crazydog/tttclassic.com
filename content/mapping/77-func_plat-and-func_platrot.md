# func_plat & func_platrot

Standard elevators/moving platforms (**func_platrot** also rotates). Both share the same underlying platform code in TTT, which adds custom sound overrides on top of their stock keyvalues (Speed, Height, Move/Stop Sound, and so on):

| Property | Default | Description |
| --- | --- | --- |
| **Custom Move Sound** (custom_movesnd) | - | Filepath to a custom .wav sound to play while moving. Overrides Move Sound if set. |
| **Custom Stop Sound** (custom_stopsnd) | - | Filepath to a custom .wav sound to play when stopping. Overrides Stop Sound if set. |

*custom_movesnd and custom_stopsnd work identically to how they do on **func_door**/**func_door_rotating**.*

***func_trackchange** and **func_trackautochange** (the less commonly used track-switching platform entities) are built on the same underlying platform code and support both of the same custom sound fields.*
