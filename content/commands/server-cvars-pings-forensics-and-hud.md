# Server CVars: Pings, Forensics & HUD

## Pings & Quick Chat

| CVar | Default | Description |
| --- | --- | --- |
| **ttt_pings** | 3 | Maximum number of ping charges a player can hold. 0 = pings disabled. |
| **ttt_ping_charge_time** | 5 | Time in seconds to recharge one ping charge. |
| **ttt_quick_chats** | 4 | Maximum number of quick chat charges a player can hold. 0 = quick chat disabled. |
| **ttt_quick_chat_charge_time** | 5 | Time in seconds to recharge one quick chat charge. |

---

## DNA & Forensics

| CVar | Default | Description |
| --- | --- | --- |
| **ttt_killer_dna_range** | 550 | Maximum distance (in game units) from a victim at which the killer's DNA sample is deposited on the body. If the killing blow is landed from farther away, no DNA sample is left on the corpse. |
| **ttt_killer_dna_lifetime** | 100 | Seconds a killer's DNA sample persists on a corpse before it decays and becomes unreadable. |
| **ttt_door_button_dna_lifetime** | 30 | Seconds that DNA deposited on doors and buttons persists after being touched. |

---

## HUD & Visual

| CVar | Default | Description |
| --- | --- | --- |
| **ttt_announce_body_found** | 1 | Broadcast a chat message to all players when a body is searched for the first time. |
| **ttt_lastwords_chatprint** | 1 | When a player is killed while typing a message, print their unfinished message to chat as their last words. |
| **ttt_detective_hats** | 1 | Give detectives a visible deerstalker hat to distinguish them from other players. |
| **ttt_detective_hats_reclaim** | 1 | Allow detectives to pick up dropped detective hats. |
| **ttt_detective_hats_reclaim_any** | 1 | Allow any player to pick up dropped detective hats. |
| **ttt_highlight_admins** | 1 | Display admins with a special highlight color on the scoreboard. |
| **ttt_playercolor_mode** | 1 | Controls how player colors are assigned. 1 = six-color palette (White, Black, Navy, Light Gray, Dark Green, Olive). 2 = twelve-color palette (White, Black, Green, Dark Green, Red, Yellow, Light Gray, Blue, Navy, Pink, Olive, Orange). 3 = any RGB color, random each round. The top and bottom colors of the model are picked separately from the same palette. 4 = every player gets their own random solid color, new each round, picked to stay apart from the colors of the other players. Any other value logs an error and uses 1. ttt_crew 1 overrides this setting. |
| **ttt_playermodel_mode** | 1 | How player models are picked from the models and skins listed in playermodels.cfg. 1 = one model and skin for everyone, new each round. 2 = every player gets their own model and skin, new each round, spread as evenly over the list as the number of players allows. This makes players easier to tell apart. Any other value logs an error and uses 1. A look a map forces with ttt_playermodel always wins. |
| **ttt_crew** | 0 | Crew mode. Every player gets one of 32 named colors that no other player has, new each round, and everyone sees them by that name ("Red", "Lime") instead of their own. Avatars are replaced, admin and developer markings are hidden, and players' own skin and model picks are ignored. Chat, the round report, body search and votes use the color name. Logs and admin output keep the real names. Overrides ttt_playercolor_mode. A change takes effect at the next round. |
| **ttt_achievement_announce** | 1 | Broadcast server-wide announcements when players unlock achievements. |
| **ttt_game_text_rate_limit** | 0.75 | Minimum seconds between any two ttt_game_text entity triggers on the server. 0 = no limit. |
| **ttt_flashlight_override** | -1 | Forces whether the flashlight is allowed, overriding the map's ttt_flashlight entity. -1 = use the entity's Enabled setting (default), 0 = force disabled, 1 = force enabled. Only takes effect inside a ttt_trigger_flashlight or on a map with a ttt_flashlight entity. Elsewhere **mp_flashlight** alone controls whether the flashlight is allowed. |
