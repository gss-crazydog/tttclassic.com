# ttt_monitor_camera

A point entity for a security camera. Every **func_monitor** that targets it shows what it sees, live.

The camera looks from its origin along its Angles, where a positive pitch looks down. Players see what the camera sees on the monitor, including the players and props around the camera, even when the camera is far away from them. A player standing in front of a camera sees themselves on its monitor.

Each camera a player can see a monitor of is an extra render of the scene on their machine. Keep the number of cameras in view at once, and their resolution and frame rate, modest.

| Property | Default | Description |
| --- | --- | --- |
| **Master** (master) | - | An **env_state**, **multisource** or other master. The camera is off while its master is off, and its monitors go black. |
| **Frame Rate** (fps) | 30 | The most times a second the picture updates. A monitor that is small in the player's view updates less often, down to a third of this. 0 updates it every frame. |
| **Field of View** (fov) | 90 | Horizontal, in degrees. It cannot be wider than the player's own, and while the player zooms in the picture holds still. |
| **Resolution** (resolution) | 256 | Height of the picture in pixels. The width follows the shape of the monitor's screen. |
| **Effect** (effect) | None | A look for the picture, see below. |
| **Parent Entity** (parent) | - | Unlike other parented entities, the camera does not have to sit on the parent's origin, so it can be placed at a lens. |

**Effect** (effect) values:

| Value | Description |
| --- | --- |
| 0 (default) | None: the picture as the camera sees it. |
| 1 | Black and White. |
| 2 | Security Camera: black and white with scanlines and moving grain. |
| 3 | Night Vision: bright green with grain. It lights what it sees within 500 units, like night vision goggles, so it shows dark areas the players there cannot see. |
| 4 | Color Security Camera: in color with scanlines and moving grain. |
| 5 | Infrared Security Camera: the grey picture of a real security camera at night. The infrared lamps around its lens light what it sees, brightest close to the camera, so it shows dark areas the players there cannot see. Players stand out bright, as cloth and skin reflect infrared well. |

**Spawnflags**:

| Value | Default | Description |
| --- | --- | --- |
| **1** (Start Off) | Off | The camera starts off, until it is triggered. |

Triggering the camera turns it on and off. It only shows while it is on and its Master, if it has one, is on too. Each round it goes back to how it started.

Give the camera a Name, and set it as the Camera of each **func_monitor** that shows it. Several cameras can have the same Name for a monitor that switches between them.

### On a map without monitors

A camera can also be added to an existing map through its entity file (

```
maps/<map>_ttt.vdf
```

) and shown on a brush entity the map already has, such as a **func_wall** with a screen texture. Add these keys to the camera there:

| Key | Description |
| --- | --- |
| monitor | The Name of the brush entity to show the camera on. |
| screen_texture | The texture of that entity's faces that show the picture. **TTT_SCREEN** if not set. |
| roles | Who may watch, as on **func_monitor**. |

A **func_monitor** can also be added there, as a copy of a brush entity of the map: give it the **model** of that entity (*"*8"*) and the **origin** where the copy's middle goes, and set its **screen_texture** to the texture of the brush's face that shows the picture. With the Mirror spawnflag (16) it is a mirror and needs no camera. The glass is the brush's face, so the face must be flat, face the way the mirror should look and have the size you want.
