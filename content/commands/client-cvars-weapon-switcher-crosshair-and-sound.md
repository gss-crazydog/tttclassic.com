# Client CVars: Weapon Switcher, Crosshair & Sound

## Weapon Switcher

| CVar | Default | Description |
| --- | --- | --- |
| **hud_fastswitch** | 0 | Enable fast weapon switching: weapons switch immediately on number key press without a confirmation step. |
| **ttt_weaponswitcher_displayfast** | 1 | Show the weapon switcher wheel even when fast switch is enabled. |
| **ttt_weaponswitcher_showtime** | 3 | Seconds the weapon switcher remains visible after the last input before auto-closing. |
| **ttt_weaponswitcher_always_show** | 0 | Keep the weapon switcher permanently visible on screen instead of auto-closing. |

---

## Crosshair

Spectating a player in first person shows that player's crosshair (style, color, size, thickness, gap, dot, outline, opacity and dynamic expansion) instead of your own. With the mouse shown, the spectator bar has a **Copy Crosshair** button that copies it into your own settings. Each bot gets a random crosshair when it joins. **ttt_disable_crosshair** 1 still hides it.

Settings > Crosshair has **Copy code** and **Paste code** buttons. A TTT code looks like `TTT-xxxxxx-xxxxxx-xxxxxx`. Paste also takes a CS2 share code (`CS...`, the format since September 2026) or an older CS:GO code (`CSGO-...`). Their gap, length and thickness are scaled from the screen height in the code to yours, and a CS circle, shot feedback or follow-recoil setting comes in as the nearest TTT look.

| CVar | Default | Description |
| --- | --- | --- |
| **ttt_disable_crosshair** | 0 | Hide the crosshair completely. |
| **ttt_dynamic_crosshair** | 1 | Expand the crosshair when moving, jumping, or firing to indicate reduced accuracy. **0** = a static crosshair, the same size with every weapon. |
| **ttt_crosshair_style** | 0 | Crosshair shape: **0** = cross, **1** = circle, **2** = T (a cross without its top arm), **3** = dot, **4** = square, **5** = quadrant (four wedges). |
| **ttt_crosshair_dot** | 0 | Draw a dot in the center of the crosshair. |
| **ttt_crosshair_outline** | 0 | Draw a 1 pixel black outline around the crosshair. |
| **ttt_crosshair_gap** | 0 | Moves the crosshair's lines out (positive) or in (negative) from the center, in pixels (range: -10–40). |
| **ttt_crosshair_color_enable** | 0 | Use a custom crosshair color instead of the default. |
| **ttt_crosshair_color_r** | 0 | Red component of the custom crosshair color (0–255). |
| **ttt_crosshair_color_g** | 255 | Green component of the custom crosshair color (0–255). |
| **ttt_crosshair_color_b** | 0 | Blue component of the custom crosshair color (0–255). |
| **ttt_crosshair_opacity** | 255 | Opacity of the crosshair (0–255). 0 = fully transparent, 255 = fully opaque. |
| **ttt_crosshair_size** | 1 | Size multiplier for the crosshair (range: 0.1–3.0). |
| **ttt_crosshair_thickness** | 1 | Line thickness of the crosshair in pixels (range: 1–10). |
| **ttt_ironsights_crosshair_opacity** | 0.8 | Crosshair opacity while aiming down sights (range: 0.0–1.0). |

---

## Sound & Notifications

| CVar | Default | Description |
| --- | --- | --- |
| **ttt_voice_enable** | 1 | Enable receiving voice chat from other players. |
| **ttt_voice_toggle** | 0 | Press the voice key once to start transmitting and again to stop, instead of holding it. |
| **ttt_voice_mute_in_background** | 1 | Mute incoming voice chat while the game window is in the background. Set to 0 to keep hearing voice chat when alt-tabbed. Windows only. On Linux, no game audio is muted in the background. |
| **ttt_voice_receive_volume** | 0.2 | Volume of incoming Steam Voice Chat (3D Positional Voice). |
| **ttt_voice_transmit_volume** | 0.5 | Volume of your own voice as heard by other players. |
| **ttt_voice_nonpositional_volume** | 0.5 | Client-side volume multiplier applied only to voice played back **without** 3D positioning. Stacks with the server's **ttt_steam_voice_nonpositional_scale**. This is separate from **ttt_voice_receive_volume** (Steam Voice Chat's receive volume), which scales all incoming Steam voice regardless of positioning. |
| **ttt_voice_record_indicator** | 0 | Show a blinking "REC" in the top right of the screen while a voice recording is running. |
| **ttt_steam_net_client_alerts** | 1 | Show a red HUD alert when your own Steam networking connection (voice P2P/Direct-IP transport) hits a real error. |
| **ttt_msg_soundcue** | 1 | Play a sound when an in-game notification message appears. |
| **ttt_soundcues** | 0 | Play audio cues when a round begins or ends. |
| **ttt_music_volume** | 0.5 | Volume of music tracks played by **ambient_music** entities (range: 0.0–1.0). |
| **ttt_flash_taskbar** | 0 | Flash the TTT Classic window in the Windows taskbar when a round begins or ends. |
| **ttt_achievement_show_announce** | 1 | Show achievement unlock messages when any player unlocks an achievement. When disabled, you will not see any achievement messages. |
| **ttt_achievement_sound** | 1 | Play a sound when any player unlocks an achievement. Has no effect if **ttt_achievement_show_announce** is disabled. |
