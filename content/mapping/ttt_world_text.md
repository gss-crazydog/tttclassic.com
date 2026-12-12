# ttt_world_text and ttt_world_text_point

Text in the world, such as a sign over a door, a room name, or rules painted on a wall. Players can't click it, it is only there to be read.

**ttt_world_text** is a brush entity. The text goes on the brush's first face with the Screen Texture (**TTT_SCREEN** from ttt.wad unless you name another one). It is centered top to bottom on that face, and long lines wrap at the face's width. Text too big for the face is made smaller so it fits. To put text on your own wooden sign, give the sign's front face your plank texture and put that texture's name in Screen Texture. To show only the text, give the brush Render Mode Texture and FX Amount 0.

**ttt_world_text_point** is the same text floating in the air at a point, as big as the text itself. It can turn to face the player.

The text stays sharp up close and works in every language the game supports. A **#TOKEN** from the game's localization files is shown in each player's language.

**Both**:

| Property | Default | Description |
| --- | --- | --- |
| **Text** (message) | - | Up to 511 characters. **\n** starts a new line. A #TOKEN from the game's localization files is shown in each player's language. |
| **Text size** (textsize) | 8 | Height of one line in world units. |
| **Font** (font) | Sans | Sans, Wide sans, Serif or Monospace. These work on every system the game runs on. |
| **Font name** (font_face) | - | A font installed on the player's system, used instead of Font. Players without it see a fallback. |
| **Font weight** (font_weight) | Normal | Normal or Bold. |
| **Text color** (color) | 255 255 255 | - |
| **Text opacity (0-255)** (alpha) | 255 | - |
| **Background color** (bgcolor) | 0 0 0 | - |
| **Background opacity (0-255)** (bgalpha) | 0 | 0 for no background. Anything between 0 and 255 lets what is behind show through. On a brush the background fills the face. |
| **Alignment** (align) | Center | Left, Center or Right. |
| **Shadow** (shadow) | None | None or Drop shadow. |
| **Draw distance** (drawdistance) | 0 | Not shown farther away than this, 0 for any distance. |
| **Draw over walls** (alwaysontop) | No | Yes shows it through walls. |
| **Roles** (roles) | - | Comma separated roles that see it, for example Traitor,Detective. Blank for everyone. The dead and spectators see it whatever the role. Nobody else is sent the text, so a traitor sign can't be read by anyone else. |

**ttt_world_text only**:

| Property | Default | Description |
| --- | --- | --- |
| **Screen Texture** (screen_texture) | TTT_SCREEN | The texture of the face the text is on. |

**ttt_world_text_point only**:

| Property | Default | Description |
| --- | --- | --- |
| **Orientation** (orientation) | Faces the player | Faces the player, Faces the player but stays upright, or Fixed (turned by Pitch Yaw Roll). |

**Spawnflags**:

| Value | Default | Description |
| --- | --- | --- |
| **1** (Start Off) | Off | Hidden until triggered. |
| **2** (Only the activator) | Off | Triggering it shows or hides it only for the player who triggered it, for example through a button. |
| **32** (Not solid) | Off | Players and bullets pass through the brush. The point version is never solid. |

Triggering it turns it on and off. A new round puts it back the way it started. With a Parent Entity it follows that entity, at the parent's origin.
