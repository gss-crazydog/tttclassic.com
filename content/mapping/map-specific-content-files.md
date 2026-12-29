# Map-Specific Content Files

## materials.txt

TTT Classic allows mappers to specify their own materials.txt file for their map.

Simply make a file named sound/maps/MAPNAME_materials.txt and add your material definitions to it. See sound/materials.txt for how the file should be formatted. This file will overwrite anything in the standard materials.txt. You do not need to redefine anything that you don't want to change.

See sound/maps/cs_office_materials.txt as an example.

> **IMPORTANT**: There MUST be a blank line at the end of the file or the last material will NOT be loaded.

*Looking for the map-specific soundscape file format ({mapname}_soundscapes.txt)? See the **env_soundscape** section in the "Sound & Soundscapes" category later in this guide.*

## Overview Images

The spectator overview (top-down map view) is made up of two files: overviews/MAPNAME.txt (zoom, origin, rotation) and an image file that the txt's IMAGE keyvalue points at.

Ship that image as overviews/MAPNAME.tga, not .bmp. A .tga-only overview is **strongly preferred**. Shipping only a .bmp causes clients to try to download .tga that was never provided.

## Map Picture

The nominate menu shows a picture of each map. Ship it as maps/MAPNAME.png, 16:10 (320x200 works well), at most 512 pixels on a side and 1 MB. Players download it from the server, so keep it small (a 256 color PNG is around 40 KB). A map without one shows a placeholder.

## Map Info

A map can explain itself to players: its traps, its secrets, how its traitor rooms work. Write the text in maps/MAPNAME_info.txt (UTF-8). It is shown in the Map Info dialog when a player joins, and again whenever they press the **Map Info** button on the pause menu. Players download the file from the server along with the map.

Translations go in maps/MAPNAME_info_LANGUAGE.txt (for example maps/ttt_foo_info_german.txt), which players with that game language see instead.

The text can be split into pages and formatted:

| Markup | Result |
| --- | --- |
| `---` on a line of its own | Starts a new page. With more than one page the dialog shows Previous/Next buttons and a progress bar. |
| # Heading | A large heading |
| ## Subheading | A smaller heading |
| - item or * item | A bullet. Indent it by two spaces per level to nest it. |
| **bold** | Bold text |
| `[color=red]text[/color]` | Colored text. Use #RRGGBB or one of white, black, gray, red, green, blue, yellow, orange, purple, pink, cyan, traitor, detective, innocent. |
| \\, \［, \* | A literal \, ［ or * |

Formatting ends at the end of its line. Line breaks are kept as written and long lines wrap. Blank lines add space. A page too long for the dialog gets a scrollbar.

```
# Welcome to ttt_foo

The [color=traitor]traitor room[/color] is behind the bookshelf in the library.
- Press the **red button** to flood the basement.
- The vents connect the kitchen and the attic.
---
## Secrets
There is a health station hidden under the stairs.
```

**HTML:** a file with HTML tags in it (*<p>*, *<h1>*, *<b>* and so on) is shown as a web page instead of the markup above. Lines of `---` split it into pages here too. Each page starts with the dialog's look (white text on black, yellow headings), and every *<style>* block in the file applies to every page, so the CSS shared by the pages goes once at the top. Images have to come from a web address (*https://*), the map's own files can't be used. Links and pop-ups open in the Steam overlay, and only web addresses (*http://*, *https://*) are followed. Players without Steam's browser, or with **ttt_info_html 0**, see the text of each page.

```
<style>
  h1 { color: #ff5546; }
  .tip { border-left: 3px solid #ffc900; padding-left: 8px; }
</style>
<h1>Welcome to ttt_foo</h1>
<p class="tip">The traitor room is behind the bookshelf in the library.</p>
---
<h1>Secrets</h1>
<p class="tip">There is a health station hidden under the stairs.</p>
```

## Map Settings

A map can set some of the server's settings while it is played, for example a higher traitor share for a big map or a round with no time limit for a map that ends by itself. Write them in maps/MAPNAME_settings.txt, one `cvar value` per line. `#` or `//` starts a comment.

```
# ttt_foo is a maze, rounds take longer and need more traitors
ttt_roundtime_minutes 15
ttt_traitor_pct 0.35
sv_gravity 600
```

- The map's values win over the server's configs (server.cfg, listenserver.cfg, maps/MAPNAME_load.cfg). An admin or a vote can still change them during the map.
- When the map ends, each setting goes back to what it was before the map, unless someone changed it in the meantime.
- Only the settings listed below can be set, each within its range. A line that names another setting or a value out of range is skipped and written to the server log as [MAP SETTINGS].
- A server can turn the files off with **ttt_map_settings** 0, or refuse single settings with **ttt_map_settings_ignore**.
- The file is only read by the server. Players do not download it.

On/off settings take 0 or 1 (on/off, yes/no and true/false work too).

| Setting | Values | Notes |
| --- | --- | --- |
| **ttt_roundtime_minutes** | 0 to 60 | 0 gives the active round no time limit. It ends only when a side wins, by kills or a **ttt_win**. The HUD shows no timer, and haste mode, **Time Ran Out Target**, **Overtime Target** and an Active Round **ttt_phase_timer** do nothing. |
| **ttt_preptime_seconds**, **ttt_posttime_seconds** | 5 to 120 | |
| **ttt_haste** | on/off | |
| **ttt_haste_starting_minutes** | 1 to 60 | |
| **ttt_haste_minutes_per_death** | 0 to 5 | |
| **ttt_spawn_wave_interval** | 0 to 10 | |
| **ttt_postround_ffa**, **ttt_postround_fall_damage** | on/off | |
| **ttt_traitor_pct** | 0.05 to 0.5 | |
| **ttt_traitor_max** | 1 to 32 | |
| **ttt_detective_pct** | 0 to 0.5 | |
| **ttt_detective_max**, **ttt_detective_min_players** | 0 to 32 | |
| **ttt_credits_traitor_starting** | 0 to 10 | |
| **ttt_player_collision**, **ttt_corpse_carrying**, **ttt_weapon_carrying**, **ttt_telefrag**, **ttt_enable_backstabs**, **ttt_dying_shot**, **ttt_newton_self_push**, **ttt_burn_kills_burn_bodies**, **ttt_smoke_gameplay_effects**, **ttt_no_nade_throw_during_prep**, **ttt_ironsights_enabled** | on/off | |
| **ttt_damage_multiplier** | 0.25 to 4 | |
| **ttt_damage_knockback**, **ttt_damage_aimpunch** | 0 to 5 | |
| **ttt_damage_slowdown** | 0 to 2 | |
| **ttt_crowbar_pushforce** | 0 to 2000 | |
| **ttt_jump_spread_scale** | 0 to 20 | |
| **ttt_killer_dna_range** | 0 to 2000 | |
| **ttt_killer_dna_lifetime**, **ttt_door_button_dna_lifetime** | 0 to 600 | |
| **sv_gravity** | 100 to 1600 | |
| **sv_airaccelerate** | 0 to 100 | |
| **sv_allowbunnyhopping**, **ttt_auto_bhop** | on/off | |
| **ttt_texture_mode** | 0 to 2 | Texture filtering on every player's game. 1 (Off) draws textures with no filtering, so pixel art stays crisp. 2 (On) forces smooth filtering. 0 leaves each player's own **gl_texturemode**, which comes back when the map ends or they leave. |
| **ttt_voice_max_distance** | 0 to 4000 | How close two players must be to hear each other and read each other's text chat. 0 turns proximity voice off. |
| **ttt_voice_max_occ_thickness** | 0 to 2048 | The most wall that voice and text chat travel through. |
| **ttt_text_chat_falloff** | on/off | |
| **ttt_text_falloff_deadzone** | 0 to 2000 | |

These are only set on a listen server, where the host picked the map. They are for test and showcase maps that one person plays through. A dedicated server skips them.

| Setting | Values | Notes |
| --- | --- | --- |
| **ttt_minimum_players** | 1 to 32 | |
| **ttt_debug_preventwin** | on/off | Rounds never end on a win. |
| **ttt_debug_actions** | on/off | The cheat actions of the map's test buttons work without **sv_cheats**. |
| **ttt_waiting_grace_time** | 0 to 60 | |
| **ttt_game_text_rate_limit** | 0 to 5 | |

To give each role its own equipment, see **Equipment for One Role** under **ttt_logic_role**.
