# ttt_web_screen

A brush entity that shows a web page, such as a news ticker, a stream on a theater wall, or a page about the map.

The page shows on the faces textured **TTT_SCREEN** (in ttt.wad), and takes the shape of the first one. The other faces are drawn as normal. Maps made with the older point version of this entity still work.

Each player's game renders the page in Steam's own browser, the same one the Server Info and Map Info pages use, so a player without Steam's browser sees a blank screen. Players can also turn web screens off in the settings (**ttt_web_screens 0**).

Only 

```
http://
```

 and 

```
https://
```

 pages are shown. The page can redirect, but nothing else it tries to open is followed, and nobody can click on it. Each screen runs a browser on every player's machine, so keep the number of screens and their resolution modest.

The page's sound plays at the screen's position in the sense that it fades out with distance like a **ttt_video_screen**'s (see the radius spawnflags) and follows the game's volume setting, but it is not positional 3D audio. A player who joins late has a video on the page put at the same time as everyone else's.

| Property | Default | Description |
| --- | --- | --- |
| **URL** (url) | - | An http or https page, at most 159 characters. |
| **Target when on/off** (target) | - | Fired with On when the screen starts and Off when it stops. |
| **Resolution** (resolution) | 1024 | Width of the page in pixels (128-2048). The height follows the screen's shape. |
| **Zoom (%)** (zoom) | 100 | The page's zoom, like a browser's (25-500). Above 100 the page is laid out larger. |
| **Volume (0-10, 10 = loudest)** (volume) | 10 | Fractional values are allowed, like ambient_generic's volume. Distance falloff still applies on top of this. |

**Spawnflags**:

| Value | Default | Description |
| --- | --- | --- |
| **1** (Start Active) | Off | Shows the page automatically shortly after map start, rather than needing a trigger/Use input first. |
| **2** (Fill with the page's video) | Off | Hides everything on the page except its video, and makes the video fill the screen. For a video site's page. |
| **4** (Small Radius) | Off | The sound fades out at roughly 500 units. |
| **8** (Medium Radius) | On | The sound fades out at roughly 800 units. Also used when none of the radius flags are set. |
| **16** (Large Radius) | Off | The sound fades out at roughly 1250 units. |
| **32** (Not solid) | Off | Players and bullets pass through the brush. |

Triggering the screen toggles it on and off. A new round goes back to the screen's own URL, and turns it off unless Start Active is set.
