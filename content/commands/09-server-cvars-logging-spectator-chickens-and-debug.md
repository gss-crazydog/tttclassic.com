# Server CVars: Votes, Map Vote, Logging, Spectator Chickens & Debug

## Votes

Players can vote to kick or ban a player: right-click them on the scoreboard and pick a reason under **Vote to Kick** or **Vote to Ban**, or use **ttt_callvote** kick or ban. Vote banning is off by default. The vote shows on everyone's HUD, and players vote with F1 (yes) and F2 (no). Those keys vote instead of running their bindings while a vote runs. The caller counts as a yes vote, bots never vote, and the player the vote is about can't vote on it. Not voting counts as no. A kick vote is cancelled if the player leaves, a ban vote keeps going and bans their SteamID if it passes. An admin can cancel a running vote with **ttt_vote_cancel**. When the map would end while a vote runs, the map change waits for the vote to finish. No vote can be called while the map vote is being announced, or once the map is changing.

| CVar | Default | Description |
| --- | --- | --- |
| **ttt_vote_duration** | 30 | Seconds a vote runs (10 to 120). |
| **ttt_vote_result_time** | 10 | Seconds a vote's result stays on the HUD after it ends (0 to 255). |
| **ttt_vote_cooldown** | 60 | Seconds after a vote ends before anyone can call another. Kept across map changes. |
| **ttt_vote_caller_cooldown** | 300 | Seconds after a player calls a vote before they can call another. Kept across reconnects and map changes. |
| **ttt_vote_min_players** | 3 | Human players needed on the server to call a vote. |
| **ttt_vote_spectators_count** | 1 | Players in spectator mode can vote. Dead players always can. |
| **ttt_vote_allow_change** | 1 | Players can change their vote while it runs. |
| **ttt_bot_map_votes** | 1 | Bots vote in the map vote. They never vote on kicks or settings. 0 leaves the map to human players. |
| **ttt_vote_admins_immune** | 1 | Admins can't be the target of a vote. |
| **ttt_votekick_enabled** | 1 | Allow vote kicking. |
| **ttt_votekick_ratio** | 0.6 | Share of everyone who can vote that must vote yes to kick. |
| **ttt_votekick_min_yes** | 2 | Fewest yes votes a kick needs, however few players can vote. |
| **ttt_votekick_ban_minutes** | 5 | Minutes a vote-kicked player is banned for, so they can't rejoin right away. *0* only kicks. A vote never bans permanently. |
| **ttt_voteban_enabled** | 0 | Allow vote banning. |
| **ttt_voteban_ratio** | 0.75 | Share of everyone who can vote that must vote yes to ban. |
| **ttt_voteban_min_yes** | 3 | Fewest yes votes a ban needs, however few players can vote. |
| **ttt_voteban_minutes** | 60 | Minutes a vote ban lasts. A vote never bans permanently, values under 1 count as 1. Bots and LAN players have no SteamID to ban and are only kicked. |

---

## Map Vote

Near the end of a map, players vote for the next one. The vote runs in prep time, so it doesn't distract from a round: in the prep time of the round when **ttt_mapvote_rounds_before** rounds are left (**mp_maxrounds**, counting that round), or in prep time once **mp_timelimit** has **ttt_mapvote_minutes_before** minutes left. With a minute or less left it starts at once. The ballot has nominated maps first and random maps after them, plus "Extend this map" while the map may still be extended. The map with the most votes is next, and a tie is broken at random. If nobody votes, the map cycle picks the next map. When the map ends, the map changes after **mp_chattime** (at least five seconds), without waiting for a key press. **ttt_mapvote_sounds** picks which announcer sounds play. An admin can start a map vote at any time with **ttt_mapvote_force**. It has no "Extend this map", and the map changes as soon as it ends.

The maps come from **ttt_mapvote_file**, one map per line with an optional minimum and maximum number of players (bots count), for example *ttt_arken 8 24*. *//* starts a comment. Without that file the map cycle is used. The current map and the last few maps played are left out. *mapvote.default.txt* is an example list of the official maps, copy it to *mapvote.txt* to use it.

Players nominate maps in chat before the vote starts, **ttt_nominate_per_player** each (a new one replaces their oldest). Typing a map's full name nominates it, and so does *nominate <name>*. Part of a name (*nominate ar*, or *ttt_ar* on its own) opens the nominate dialog with the matching maps, and *nommenu* opens it with every map. *noms* lists the nominations, and *cancel <map>* takes yours back. *currentmap*, *nextmap* and *timeleft* (rounds and minutes left) answer just the player who asked. These never show in chat, and a leading ! or / is fine.

Players can also rock the vote: typing *rtv* (or *rockthevote*) in chat asks for a new map. Once **ttt_rtv_ratio** of the human players have, the map vote starts without "Extend this map", and the map it picks comes when the round being played ends. If the vote had already picked the next map, that map just comes sooner. If nobody votes, the map stays. Rock the vote opens **ttt_rtv_wait** minutes into a map.

| CVar | Default | Description |
| --- | --- | --- |
| **ttt_mapvote_enabled** | 1 | Vote for the next map near the end of each map. |
| **ttt_mapvote_rounds_before** | 2 | Vote in the prep time of the round when this many rounds are left, counting that round (*1* is the last round). *0* votes after the last round. |
| **ttt_mapvote_minutes_before** | 3 | With **mp_timelimit**, vote in the first prep time once this many minutes are left. With a minute or less left the vote starts at once. |
| **ttt_mapvote_options** | 5 | Maps on the ballot (2 to 7, one less while "Extend this map" is offered). |
| **ttt_mapvote_duration** | 30 | Seconds the map vote runs (10 to 120). |
| **ttt_mapvote_file** | mapvote.txt | The map list. The map cycle is used when the file is missing or empty. |
| **ttt_mapvote_exclude_recent** | 3 | Leave this many of the last maps played off the ballot. |
| **ttt_mapvote_max_extends** | 1 | How many times one map can be extended. *0* never offers it. |
| **ttt_mapvote_extend_rounds** | 3 | Rounds an extension adds, with **mp_maxrounds**. |
| **ttt_mapvote_extend_minutes** | 15 | Minutes an extension adds, with **mp_timelimit**. |
| **ttt_mapvote_sounds** | 31 | Announcer sounds to play, added up: 1 get ready, 2 countdown, 4 vote start, 8 result, 16 map change. *0* plays none. |
| **ttt_nominate_enabled** | 1 | Players can nominate maps for the ballot. |
| **ttt_nominate_max** | 3 | Most nominations in all. |
| **ttt_nominate_per_player** | 1 | Nominations one player can have. Past this, their oldest nomination makes room for the new one. |
| **ttt_rtv_enabled** | 1 | Players can rock the vote by typing *rtv* in chat. |
| **ttt_rtv_ratio** | 0.6 | Share of the human players who must type *rtv*. At least one. |
| **ttt_rtv_wait** | 3 | Minutes into a map before *rtv* opens. |

---

## Logging

| CVar | Default | Description |
| --- | --- | --- |
| **ttt_log_damage_for_console** | 1 | Track detailed damage events in memory so they can be printed via **ttt_print_damagelog**. |
| **ttt_damagelog_save** | 0 | Save a damage log file to disk at the end of each round. |

---

## Spectator Chickens

*When enabled, dead players can spawn as chickens at chicken spawn points placed around the map. The chicken has a meter that controls how many movement actions it can perform. The meter size depends on the chicken's score (net kills minus deaths): a positive score expands the meter up to **ttt_spec_chicken_max_bonus**. A negative score shrinks it toward **ttt_spec_chicken_base_bonus** + **ttt_spec_chicken_max_penalty**.*

| CVar | Default | Description |
| --- | --- | --- |
| **ttt_spec_chicken** | 0 | Enable spectator chickens. |
| **ttt_spec_chicken_force** | 200 | Physics impulse applied to the chicken on each movement action. Higher values make the chicken move faster. |
| **ttt_spec_chicken_base_bonus** | 8 | Base meter size (number of movement actions) when the chicken's score is neutral (zero). |
| **ttt_spec_chicken_max_penalty** | -6 | Maximum reduction to the meter limit from a negative score. A chicken with the worst score has a meter of base_bonus + max_penalty (default: 8 + (−6) = 2 actions). |
| **ttt_spec_chicken_max_bonus** | 16 | Maximum increase to the meter limit from a positive score. A chicken with the best score has a meter of base_bonus + max_bonus (default: 8 + 16 = 24 actions). |
| **ttt_spec_chicken_recharge_time** | 1 | Seconds to recharge one unit of the chicken meter. |
| **ttt_spec_chicken_respawn_time** | 30 | Seconds a dead spectator must wait to respawn as a new chicken after their previous one was killed. |
| **ttt_spec_chicken_enable_attack** | 1 | Allow chickens to perform a peck attack on players. |
| **ttt_spec_chicken_attack_damage** | 1.0 | Damage dealt per peck attack. |
| **ttt_spec_chicken_noisemaker** | 1 | Allow chickens to emit a noise with secondary attack. |
| **ttt_spec_chicken_noisemaker_delay** | 2 | Minimum seconds between chicken noisemaker activations. |

---

## Bots

| CVar | Default | Description |
| --- | --- | --- |
| **ttt_bot_difficulty** | 3 | How good bots are, from 1 (easiest) to 5 (hardest). Harder bots react to a new target faster, flick onto it and aim more accurately. Traitor bots react and aim twice as well as the level says. Each bot also gets four traits when it joins (such as observant, trusting or a good shot), and a harder level gives traits that make it play better. |
| **ttt_bot_quota** | 0 | How many bots the server keeps, 0 to add and remove them only by hand. Bots only play while at least one person is on the server and not spectating. **ttt_bot_add** and **ttt_bot_kick** change it. During a round a living bot is only removed once it dies or the round ends. |
| **ttt_bot_quota_mode** | fill | *fill* keeps the number of players at **ttt_bot_quota**, so a bot leaves when a person joins and comes back when they leave. *exact* keeps **ttt_bot_quota** bots however many people there are. |
| **ttt_bot_emulate_ping** | 0 | *1* shows bots on the scoreboard with a ping like the people's instead of BOT. It changes only what is shown. |
| **ttt_bot_leaving** | 1 | *1* lets a bot that has grown very bored or angry leave after a round, and **ttt_bot_quota** brings in a new one. Only while **ttt_bot_quota** is above 0, so bots added by hand never leave. |
| **ttt_bot_chat** | 1 | *1* lets bots chat now and then (a greeting, "gg", a line when they die), typing for a moment first like a person. |
| **ttt_bot_chat_language** | english | The language of the bots' chat lines in the server log and in what other bots read, the name of a file *bot_chat/bot_chat_<language>.txt* (english, german, russian and so on). Players see the lines in their own game language. Lines a language does not have are said in English. |

---

## Debug CVars

*These require **sv_cheats** 1.*

| CVar | Default | Description |
| --- | --- | --- |
| **ttt_debug_preventwin** | 0 | Prevent the round from ending (requires **sv_cheats** or **ttt_debug_actions**). |
| **ttt_debug_actions** | 0 | Let the test buttons of a test or showcase map (and **ttt_debug_preventwin**) work without **sv_cheats**. Those maps set it in their settings file, which only does so on a listen server. Achievements are off while it is on. |
| **ttt_debug_self_dna_scan** | 0 | Allow the DNA scanner to collect a sample from the local player's own body (requires **sv_cheats**). |
