# game_text

The stock HUD text message, drawn on the screen of the activator, or of every player with the All Players spawnflag. TTT adds a placeholder for the activator's name. Everything else works as in stock Half-Life.

| Property | Default | Description |
| --- | --- | --- |
| **Message Text** (message) | - | The text to show. **{activator}** is replaced with the name of the player that triggered it, for example "{activator} opened the vault". If it was not triggered by a player it is replaced with nothing, so make sure only players can fire it. It works with every Text Effect, including Scan Out. |

The same placeholder works in **ttt_game_text**. See the ttt_game_text section earlier in this guide.
