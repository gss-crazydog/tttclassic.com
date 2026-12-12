# Client CVars: HUD & Interface

## HUD & Interface

![The HUD in a round: role, health and credits, the weapon switcher, notices and a player's name under the crosshair.](images/commands/hud.jpg)

| CVar | Default | Description |
| --- | --- | --- |
| **ttt_game_event_time** | 12 | Seconds that game event notifications (round start messages, kill announcements, etc.) remain on screen. |
| **ttt_show_teammate_buys** | 1 | Show a notification when a traitor or detective teammate buys equipment, naming what they bought. |
| **ttt_info_html** | 1 | Show HTML Map Info and HTML or web address Server Info as web pages. *0* shows only their text, or the web address. |
| **ttt_mainmenu_news** | 1 | Show the game's latest Steam announcement on the main menu. The X on the card sets it to *0*. |
| **ttt_mainmenu_workshop** | 1 | Show the Workshop's trending items on the main menu. The X on the card sets it to *0*. |
| **ttt_diagnostics** | 0 | Send anonymous diagnostic data to the TTT Classic developers, as listed in docs/diagnostics.md. Asked once on first launch, and takes effect at once. The answer is kept in ttt_diagnostics_consent.txt, not in config.cfg. A server cannot change it. Crash reports are separate, you are asked at each crash. |
| **ttt_web_screens** | 1 | Show the web pages of a map's in-world screens (*ttt_web_screen*, *ttt_youtube_screen*). *0* leaves them blank, which also starts no browser. |
| **ttt_monitors_per_frame** | 4 | How many cameras (*ttt_monitor_camera*, shown on *func_monitor*) and mirrors (*func_monitor* with the Mirror flag) are rendered in one frame. Each is an extra render of the scene, so with more cameras in view than this the nearest ones go first and the others take turns. *0* shows no camera pictures, monitors stay black. |
| **ttt_world_panels** | 0 | *1* shows the C4 arm and defuse dialogs and the body search in the world, at the C4 or corpse, instead of on the screen. Aim the crosshair at one up close and click to use it. |
| **ttt_startpopup_duration** | 17 | Seconds the role information popup is displayed at the start of a round. |
| **ttt_tips_enable** | 1 | Show gameplay tips at the bottom of the screen while spectating. |
| **ttt_minimal_targetid** | 0 | Use a simplified target ID display under the crosshair (no karma text, hints, or extra info). |
| **ttt_spray_names** | 0 | Show "Spray by NAME" under the crosshair after resting it on a player's spray for a second. |
| **ttt_health_label** | 0 | Show a text label (e.g. "Healthy", "Wounded") on the health bar. |
| **ttt_hud_show_self** | 0 | Show your own name and avatar icon on the HUD status panel. |
| **ttt_hud_callout** | 1 | On maps with named areas, show the name of the area you are in above the role panel. |
| **ttt_radar_callouts** | 1 | On maps with named areas, show the area name under radar blips, C4 markers and detective calls. |
| **ttt_hud_name_avatars** | 1 | Show players' Steam avatars beside their names: under the crosshair, over their heads, on the spectator bar and on the spectator map. |
| **ttt_gamepad_text_input** | 1 | Open Steam's on-screen keyboard when a text field gets focus. 1 = on a Steam Deck and in Big Picture, 0 = never. 2 = always ask for it, but Steam refuses outside Big Picture, so that is only for testing. |
| **ttt_steam_input** | 1 | Use TTT Classic's Steam Input actions when the controller's Steam configuration binds them. 0 = ignore them and use the controller as a plain gamepad. |
| **ttt_pad_look_sens** | 1 | Look sensitivity of a controller using Steam Input actions, multiplied with **sensitivity**. |
| **ttt_pad_invert_y** | 0 | Invert the vertical look of a controller using Steam Input actions. |
| **ttt_hud_show_credits** | 1 | Show your current equipment credits on the HUD status panel (Traitor/Detective only). |
| **ttt_hud_show_spec_equipment** | 1 | While spectating a detective or a fellow traitor, show icons for the passive equipment (armor, blast shield, radar, disguise, laser sight) they're carrying. |
| **ttt_hud_show_miniscoreboard** | 1 | During a round, show one square per player at the top of the screen. A square stays dark until that player's body is confirmed, then takes their role color. Traitors and spectators also see a lighter square for players who are dead but not found yet. The square of a player you tag Missing on the scoreboard is crossed out until you know they are dead. |
| **ttt_hud_show_stats_disabled** | 1 | Show a notice next to the version in the top left corner while your achievements and stats are not recorded, with the reason (cheats, bots, too few players, the map, or Steam stats not loaded). |
| **ttt_hud_vote_minimal** | 0 | Show votes in a smaller panel: no map pictures or avatars, smaller rows, and no caller, vote count or key hint lines. |
| **ttt_hide_avatar** | 0 | Hide your Steam avatar from other players. |
| **ttt_hud_show_ammo_type** | 1 | Display the ammo type name on the ammo counter bar. |
| **ttt_hud_map_name_format** | 0 | Display the map filename (e.g. ttt_67th) instead of the friendly map title in the HUD. |
| **ttt_enable_pings** | 1 | Enable the ping marker system. |
| **ttt_enable_ping_sounds** | 1 | Play a sound when a ping marker is placed. |
| **ttt_corpse_call_sound** | 1 | Play a sound when someone calls a detective to a body (detectives only). |
| **ttt_traitor_glow** | 1 | Make fellow traitors glow, through walls too (visible only to traitors). |
| **ttt_corpse_glow** | 1 | Show a glow outline on searched corpses to make them easier to spot. |
| **ttt_spectator_glow** | 1 | While spectating, make living players glow in their role color. Revealed traitors glow wherever they are, the other roles only while out of sight. |
| **ttt_dna_glow** | 1 | While holding the DNA scanner, make everything it can take a sample from pulse green (bodies, weapons, buttons, doors that open when walked into, and other items), even if there is no DNA on it now. |
| **ttt_freezecam** | 1 | Shows the freeze cam when another player kills you. |
| **ttt_freezecam_time** | 4 | Seconds the freeze cam holds on your killer before you go to spectator. |
| **hud_draw** | 1 | Show the HUD. 0 = hide all HUD elements. Text and panels in the world (ttt_world_text, ttt_world_ui, ttt_world_panels) stay. |
| **hud_drawhistory_time** | 5 | Seconds that ammo pickup and damage history entries remain visible in the HUD history panel. |
| **hud_saytext** | 1 | Show player chat messages in the HUD. |
| **hud_saytext_time** | 12 | Seconds that chat messages remain on screen. |
| **hud_saytext_sound** | 0.5 | Volume of the chat message notification sound. 0 = silent. |
| **default_fov** | 90 | Default field of view in degrees (range: 1–179). |
| **zoom_sensitivity_ratio** | 1.2 | Mouse sensitivity multiplier applied while zoomed in (e.g. with the sniper scope). |

HUD insets (**Settings**, **Interface**, **HUD Insets**) move the HUD in from the screen edges by a number of pixels and are kept for each screen resolution in *hud_insets.vdf* in the *ttt* folder. A resolution with no entry of its own uses the pixel values of the largest resolution in the file that is no wider and no taller. Changing them in Settings saves an entry for the current resolution only, so setting both to *0* there turns the inset off for that resolution alone.
