# HUD Messages & Player Feedback

Two point entities let a map push text directly onto a player's screen without needing a custom HUD system: **ttt_game_text** for a top-right message box, and **ttt_point_message** for floating world-space text anchored to a location. Both support restricting who sees the message by role. In **ttt_game_text** and the stock **game_text**, **{activator}** in the message is replaced with the name of the player that triggered it.
