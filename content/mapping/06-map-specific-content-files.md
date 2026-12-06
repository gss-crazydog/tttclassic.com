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
