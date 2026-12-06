# func_tracktrain

A path-following train platform. TTT adds a pushable mode and four custom sound overrides on top of the stock keyvalues (Sounds, Wheels, Height, Speed, and so on):

| Property | Default | Description |
| --- | --- | --- |
| **Friction (Pushable)** (friction) | 80 | Only with the Pushable flag. How fast the train slows down on its own, in units per second per second. A slope steeper than about 6° (with the default gravity) makes it roll down. |
| **Custom Sound** (custom_sound) | - | Filepath to a custom .wav sound to play while moving. Overrides Sounds if set (e.g. plats/ttrain1.wav). |
| **Custom Ignition Sound** (custom_ignitionsnd) | - | Filepath to a custom .wav sound to play when a player starts driving the train. Defaults to plats/train_use1.wav if not set. |
| **Custom Start Sound** (custom_startsnd) | - | Filepath to a custom .wav sound to play once when the train starts moving. Defaults to plats/ttrain_start1.wav if not set. |
| **Custom Stop Sound** (custom_stopsnd) | - | Filepath to a custom .wav sound to play once when the train stops moving. Defaults to plats/ttrain_brake1.wav if not set. |

**Spawnflags**: One new flag alongside the stock set:

| Value | Default | Description |
| --- | --- | --- |
| **16** (Pushable) | Off | Players push the train along its track by walking into it, at the speed they walk, up a slope too. On a slope it rolls down by itself, and on its own it slows down and comes to rest. Someone riding it does not push it. It stops when it runs into something instead of hurting it, and nobody can drive it. Speed is its top speed, and it waits where it is placed (keep Initial speed 0). Point First stop target at the path_track it starts on, which can be in the middle of the track so it can be pushed both ways. Each round it goes back to that path_track. Two pushable trains that run into each other trade their speeds, one stops against a train standing still, and a moving train that is not pushable breaks it into metal gibs (back at the next round). |

Unlike **func_plat**/**func_platrot**, **func_tracktrain** does not use the shared PlatSounds base class. These custom sound fields are their own, separate addition.
