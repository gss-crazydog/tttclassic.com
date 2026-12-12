# func_vehicle

A drivable vehicle (car, truck, or boat) that follows a path_track chain like func_tracktrain, but can be steered off it by a driver. TTT adds two custom sound overrides on top of the stock keyvalues (Sounds, Length, Width, Height, Speed, Acceleration, and so on):

| Property | Default | Description |
| --- | --- | --- |
| **Custom Sound** (custom_sound) | - | Filepath to a custom .wav sound to play while moving. Overrides Sounds if set (e.g. plats/vehicle1.wav). |
| **Custom Ignition Sound** (custom_ignitionsnd) | - | Filepath to a custom .wav sound to play when a player starts driving the vehicle. Defaults to plats/vehicle_ignition.wav if not set. |

custom_sound works identically to how it does on **func_tracktrain**.
