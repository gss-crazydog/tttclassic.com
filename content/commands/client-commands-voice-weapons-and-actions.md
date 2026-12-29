# Client Commands: Voice, Weapons & Actions

*Client commands are run from the player's console or bound to keys. Commands using + / - notation are hold-to-activate (press and release). Default keys listed are set by TTT Classic automatically on first launch and can be rebound in Settings.*

---

## Voice & Chat

| Command | Default Key | Description |
| --- | --- | --- |
| **+ttt_voicerecord** | V | Hold to transmit voice chat to all players in range. With ttt_voice_toggle 1, press once to start and again to stop. |
| **+traitor_voicerecord** | Shift | Hold to transmit voice only to fellow traitors (traitors only). All special voice, including Detective intercom, is disabled while ttt_lan_party_mode is on, so this key instead reveals your true role/color/scoreboard tint for as long as it's held. Detectives are unaffected since their role is always shown. |
| **messagemode3** | Y | Open the all-chat text input. |
| **messagemode4** | U | Open the team text chat input. |
| **ttt_radio** | X | Open the quick chat menu. Can also be bound with a numeric argument to send a specific message directly, e.g. bind "x" "ttt_radio 1". |
| **ttt_cycle_mute_team** | F2 | Cycle through mute options: nobody → living players → all → spectators. |
| **ttt_voice_record_start** | — | Start saving your own voice to an audio file in ttt/voice_recordings/, so you can use it as the voice track when editing a gameplay video. The file covers the whole recording from start to finish, with silence whenever you are not talking, so it lines up with your footage. It sounds like other players hear you, including traitor voice, underwater and room echo effects. It keeps recording when the map changes. Only works on servers that use Steam voice chat. Use ttt_voice_record_indicator to show when it is recording. |
| **ttt_voice_record_stop** | — | Stop the recording and print where the file was saved. The file runs a few seconds past the moment you stop, so an echo is not cut off. The recording also stops when you quit the game. |

---

## Weapon & Equipment

| Command | Default Key | Description |
| --- | --- | --- |
| **slot1**–**slot5** | 1–5 | Switch to weapon slot 1–5. |
| **slot6**–**slot10** | 6–0 | Switch to weapon slot 6–10. |
| **invprev** / **invnext** | Mouse wheel | Cycle to the previous / next weapon. |
| **lastinv** | Q | Switch to the last weapon used. |
| **ttt_equipswitch** | V | Switch to the active equipment item. If already holding it, switches back to the previous weapon. |
| **ttt_unarmed** | H | Switch to the holstered (fists/unarmed) slot. |
| **ttt_toggle_laser** | L | Toggle the Laser Sight equipment item on or off (requires Laser Sight equipment). |
| **ttt_use_equipment [class name]** | N | Use a passive item that has something to turn on, from a Lua script. With several of them a menu asks which one. With a class name it uses that one, e.g. bind "j" "ttt_use_equipment equip_goggles". |
| **ttt_quickslot *slot*** | - | Switch directly to weapon slot number slot. If already on that slot, switches back to the last used weapon. |
| **drop_weapon** | G | Drop the currently held weapon onto the ground. |
| **drop_ammo** | Z | Drop a box of ammo for the current weapon. |
| **impulse 100** | F | Toggle the flashlight. |
| **impulse 201** | T | Spray your decal logo on a surface. With ttt_spray_names 1, resting the crosshair on a spray for a second shows who sprayed it. |
| **equip** | C | Open the equipment purchase menu. |
| **purchase *id*** | - | Purchase a specific equipment item by its numeric ID. Can be bound to a key for quick buying, e.g. bind "kp_ins" "purchase 8". |
| **ttt_toggle_disguise** | KP Enter | Toggle the Disguiser item on or off. |

---

## In-Game Actions

| Command | Default Key | Description |
| --- | --- | --- |
| **ttt_confirm_death** | - | Confirm the death of a corpse you are looking at (marks it as identified on the scoreboard). |
| **ttt_ping** | Mouse3 | Place a ping marker at the location you are looking at. |
| **ttt_traitor_ping** | B | Place a ping marker visible only to fellow traitors (and observers). Traitors only. Only when ttt_lan_party_mode is 1. |
| **radar_scan** | - | Trigger a manual radar scan (requires Radar equipment). |
| **scan** | - | Trigger a manual DNA scanner scan (requires DNA Scanner equipment). |
| **toggleduck** | - | Toggle ducking state. |
| **ttt_callvote** *<gag\|ungag\|kick\|ban> <nick/#userid> ...* or *cvar <setting> [value]* | - | Call a vote to gag, ungag, kick or ban a player, or to change a server setting (see Voting on Settings in the Votes section). Reasons for kick/ban: 1 random killing, 2 ghosting, 3 mic or chat spam, 4 AFK, 5 other. Also in the scoreboard's right-click menu as "Vote to Gag", "Vote to Ungag", "Vote to Kick" and "Vote to Ban". |
| **ttt_votecvar_list** | - | Used by Player Tools to ask for the settings players can vote on. |
| **ttt_nominate** *[map]* | - | Nominate a map for the map vote. Part of a name opens the nominate dialog filtered to it, no name opens it with every map. Typing a map's name in chat does the same. |
| **ttt_rtv** | - | Rock the vote, like typing *rtv* in chat. |
| **ttt_nominate_list** *<page> [filter]* | - | Used by the nominate dialog to ask for a page of the map list. |
