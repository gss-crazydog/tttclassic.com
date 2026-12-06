# ttt_youtube_screen

A **ttt_web_screen** for YouTube videos. It always shows only the video, filling the screen, and players can choose what it plays.

A player who triggers it, through a **func_button** that targets it for example, is asked for a video in a dialog. They can paste any YouTube link (a watch page, youtu.be, Shorts, an embed or a live link) or type the video's 11 character ID. Only the ID is taken from what they type, and the screen opens its own YouTube address for that video, never the typed text. The screen turns on when a video is chosen. The server log records who chose which video. One screen changes at most every 3 seconds.

Triggered by anything other than a player (a relay, a timer), it turns on and off like a **ttt_web_screen**. On and Off (a **trigger_relay** with Trigger State On or Off) always turn it on or off, even when a player pressed the button that fired the relay. Only a toggle from a player asks for a video.

Everything else works as on **ttt_web_screen**: each player's Steam browser renders it, players can turn web screens off (**ttt_web_screens 0**), and the sound fades out with distance. Every player sees the same point of the video, including players who join late. Once a player's ads finish, the video is put at the time since it was chosen, and again after an ad break in the middle, so ads cost a player part of the video rather than putting them behind everyone else.

| Property | Default | Description |
| --- | --- | --- |
| **Video** (video) | - | The video it starts with: a YouTube link or an 11 character video ID. |
| **Target when on/off** (target) | - | Fired with On when the screen starts, including when a player chooses a video, and Off when it stops. |
| **Resolution** (resolution) | 1024 | Width of the page in pixels (128-2048). The height follows the screen's shape. |
| **Volume (0-10, 10 = loudest)** (volume) | 10 | Fractional values are allowed, like ambient_generic's volume. Distance falloff still applies on top of this. |

**Spawnflags**:

| Value | Default | Description |
| --- | --- | --- |
| **1** (Start Active) | Off | Shows the starting video automatically shortly after map start. |
| **4** (Small Radius) | Off | The sound fades out at roughly 500 units. |
| **8** (Medium Radius) | On | The sound fades out at roughly 800 units. Also used when none of the radius flags are set. |
| **16** (Large Radius) | Off | The sound fades out at roughly 1250 units. |
| **32** (Not solid) | Off | Players and bullets pass through the brush. |

A new round goes back to the starting video, and turns the screen off unless Start Active is set.

A 16:9 screen face (for example 256 by 144) fits most videos. Maps made with the older point version of this entity still work.
