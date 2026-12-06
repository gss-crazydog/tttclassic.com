# ttt_game_text

An entity that displays a message in the top right message area.

| Property | Default | Description |
| --- | --- | --- |
| **Message** (message) | - | The text content that will be displayed. **{activator}** is replaced with the name of the player that triggered it, for example "{activator} opened the vault". If it was not triggered by a player it is replaced with nothing, so make sure only players can fire it. |
| **Color (R G B)** (textcolor) | 255 255 255 | The color of the message, defined by three numbers for Red, Green, and Blue (e.g., "255 0 0" for red). |
| **Background Color (R G B)** (bgcolor) | -1 -1 -1 | The background color of the message box, defined by three numbers for Red, Green, and Blue (e.g., "255 0 0" for red). Use "-1 -1 -1" for transparent/default. |
| **Players that should receive the message** (receive) | Activator only | Determines who will see the message. Options are: Activator only, All players, Detectives only, Traitors only, or All except traitors. |
