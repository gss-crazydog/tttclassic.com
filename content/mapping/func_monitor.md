# func_monitor

A brush entity whose screen shows what a **ttt_monitor_camera** sees. Build the whole monitor as one **func_monitor** and texture its screen faces with **TTT_SCREEN** from ttt.wad. Only those faces show the picture, every other face is drawn as normal.

The picture is stretched to fill the screen the way the texture is laid out on it, so a screen the shape of the picture you want (4:3, 16:9) and an unrotated texture work best. It is drawn at full brightness, unaffected by the map's lighting, and not on the back of a face.

The screen stays black (the **TTT_SCREEN** texture) while the camera is off, or when the player's role may not watch it. Players whose role may not watch it are also not sent what the camera sees.

| Property | Default | Description |
| --- | --- | --- |
| **Camera** (target) | - | The **ttt_monitor_camera** it shows. Several cameras can have this name, it starts on the first. |
| **Switch Delay** (switch_delay) | 0 | Seconds before it shows the next of its cameras by itself. 0 only switches when triggered. |
| **Screen Texture** (screen_texture) | TTT_SCREEN | The texture of the faces that show the picture. All frames of an animated texture count. |
| **Mirror Resolution** (resolution) | 512 | Only with the Mirror flag. Height of the mirror's picture in pixels, the width follows the player's view. |
| **Roles** (roles) | - | Comma separated roles that may watch it, for example <br><br>```
Traitor,Detective
```<br><br>. Blank lets everyone watch. The dead and spectators always can. |
| **Strength** (health) | 0 | 0 cannot be broken. Otherwise it breaks like a **func_breakable**, the picture goes with it, and it comes back with the round. |
| **Material type** (material) | Glass | The sounds and gibs it breaks with, as on **func_breakable**. |
| **Gibs Direction** (explosion) | Random | As on **func_breakable**. |
| **Gib Model** (gibmodel) | - | As on **func_breakable**. |

**Spawnflags**:

| Value | Default | Description |
| --- | --- | --- |
| **16** (Mirror) | Off | The monitor is a mirror, see Making a mirror below. |

### Switching cameras

Give several cameras the same Name and set it as the monitor's Camera. Triggering the monitor shows the next of them, in the order they are in the map, and after the last it goes back to the first. With a Switch Delay it also moves on by itself, and triggering it starts the delay over. Triggering does not break the monitor. Each round it goes back to the first camera.

The render fields work as on any brush. **env_render** can fade the monitor, and the picture fades with it.

### Making a mirror

A monitor with the **Mirror** spawnflag is a mirror. Its screen shows the room as the player would see it reflected there, from wherever they stand and look. It needs no camera, leave its Camera empty.

1. Build the monitor as above: a **func_monitor** with one flat **TTT_SCREEN** face for the glass, not turned by angles.
2. Set the **Mirror** spawnflag.

- On a wall, put the glass flat on the wall with the screen face looking into the room. In the middle of a room, texture the back of the monitor with NULL.
- Put the glass where a mirror would hang, with its middle about 64 units above the floor, which is a standing player's eye height.
- The picture is drawn from where the player's reflection stands, so what is behind the wall does not matter: it can be solid, empty or another room.
- The player sees their own body, and everything else in the room that they can see.
- A mirror is a whole extra render of the scene while it is in view, and the number of cameras and mirrors rendered at once is limited by the player's *ttt_monitors_per_frame*. Keep the mirrors few.
- A mirror fades in and out instead of switching. It shows its full reflection up to 1024 units from the player, fades to the monitor's screen texture by 1792 units and is not rendered beyond, and it fades the same way when it comes into view or leaves it. Nearer mirrors are rendered first and more often.
- To turn a mirror off, fade the monitor out with an **env_render** (render mode Texture, amount 0). A mirror that is faded out completely is not rendered.
- The picture is 512 pixels high unless you set **Mirror Resolution**, and never more than the height of the player's screen. A mirror's render costs more the higher it is, so raise it only for a mirror seen close up.
- A mirror does not reflect other mirrors: where one is seen in another, it shows what it showed the player last, or the plain screen texture if the player has not looked at it.

Several monitors can show the same camera, each with its own Roles. A camera only renders for players who may watch at least one of the monitors showing it.
