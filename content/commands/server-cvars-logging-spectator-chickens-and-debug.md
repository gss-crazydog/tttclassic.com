# Server CVars: Logging, Spectator Chickens & Debug

## Logging

| CVar | Default | Description |
| --- | --- | --- |
| **ttt_log_damage_for_console** | 1 | Track detailed damage events in memory so they can be printed via **ttt_print_damagelog**. |
| **ttt_damagelog_save** | 0 | Save a damage log file to disk at the end of each round. |
| **ttt_crash_reports** | 0 | Send crash reports from a dedicated server to the TTT Classic developers. A report includes part of the server's memory, which can contain the names, Steam IDs, IP addresses and chat of connected players. Listen servers ignore this, the host is asked at each crash instead. |
| **ttt_server_diagnostics** | 0 | Send anonymous diagnostic data from a dedicated server to the TTT Classic developers: performance, round and feature counts and server errors, as listed in docs/diagnostics.md. No player names, Steam IDs, IP addresses or chat, and no crash reports. Listen servers ignore this, the host's ttt_diagnostics setting decides there. |

---

## Spectator Chickens

*When enabled, dead players can spawn as chickens at chicken spawn points placed around the map. The chicken has a meter that controls how many movement actions it can perform. The meter size depends on the chicken's score (net kills minus deaths): a positive score expands the meter up to **ttt_spec_chicken_max_bonus**. A negative score shrinks it toward **ttt_spec_chicken_base_bonus** + **ttt_spec_chicken_max_penalty**.*

| CVar | Default | Description |
| --- | --- | --- |
| **ttt_spec_chicken** | 1 | Enable spectator chickens. |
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

An admin on the server can show or set any of these from their own console, as **ttt_bot_quota** or **ttt_bot_quota 4**.

| CVar | Default | Description |
| --- | --- | --- |
| **ttt_bot_difficulty** | 3 | How good bots are, from 1 (easiest) to 5 (hardest). Harder bots react to a new target faster, flick onto it and aim more accurately. Traitor bots react and aim twice as well as the level says. Each bot also gets four traits when it joins (such as observant, trusting or a good shot), and a harder level gives traits that make it play better. |
| **ttt_bot_quota** | 0 | How many bots the server keeps. Adding a bot raises it and removing one any way (**ttt_bot_kick**, **kick**, the scoreboard, a vote) lowers it, so 0 means no bots and **ttt_bot_kickall** sets it to 0. Bots only play while at least one person is on the server, and a spectator counts unless **ttt_bot_with_spectators** is 0. During a round a living bot is only removed once it dies or the round ends. |
| **ttt_bot_quota_mode** | fill | *fill* keeps the number of players at **ttt_bot_quota**, so a bot leaves when a person joins and comes back when they leave. *exact* keeps **ttt_bot_quota** bots however many people there are. |
| **ttt_bot_emulate_ping** | 0 | *1* shows bots on the scoreboard with a ping like the people's instead of BOT. It changes only what is shown. |
| **ttt_bot_leaving** | 1 | *1* lets a bot that has grown very bored or angry leave after a round, and **ttt_bot_quota** brings in a new one. |
| **ttt_bot_rdm** | 0 | *1* lets bots kill someone with no reason now and then, as people sometimes do: when very angry or bored, to get back at whoever killed them last, or more often with the rdmer trait. *0* keeps them to real suspicion. |
| **ttt_bot_chat** | 1 | *1* lets bots chat now and then (a greeting, "gg", a line when they die), typing for a moment first like a person. |
| **ttt_bot_names_custom** | (empty) | Names for bots, separated by commas (*Alice, Bob, Carol*). A new bot takes one that is free, and generated names are used once they run out. |
| **ttt_bot_name_prefix** | (empty) | Put in front of every bot name, such as *[BOT]*. |
| **ttt_bot_names_leet** | 1 | *1* lets generated bot names swap letters for digits now and then. *0* keeps them to plain letters. |
| **ttt_bot_names_numbers** | 1 | *1* lets generated bot names carry numbers. *0* gives names without digits. |
| **ttt_bot_playermodel** | (empty) | The player model every bot wears, any folder of *models/player* (*arctic*, *barney*, *zombie*, a custom model, ...). One that does not come with the game is downloaded by everyone who joins. Read when a map loads. Empty lets bots get models like people do (*ttt_playermodel_mode*). |
| **ttt_bot_with_spectators** | 1 | *1* keeps the bots of **ttt_bot_quota** playing while the only people on the server spectate. *0* removes them until someone plays (during a round, only dead bots leave). |
| **ttt_bot_traits** | 1 | *1* gives each bot four traits that shape how it plays (aggressive, timid, sniper, chatty and so on). *0* makes every bot play the same plain way. |
| **ttt_bot_moods** | 1 | *1* lets bots get angry, rattled and bored over a game, which changes their aim, chat and choices. *0* keeps every bot calm, and then no bot leaves on its own. |
| **ttt_bot_plans** | 1 | *1* lets traitor bots make a plan a few seconds into a round: stalk someone, plant C4, back up a human traitor. |
| **ttt_bot_plant** | 1 | *1* lets traitor bots buy and plant C4. |
| **ttt_bot_defuse** | 1 | *1* lets bots defuse C4 they find. |
| **ttt_bot_health_stations** | 1 | *1* lets bots heal at health stations. |
| **ttt_bot_noises** | 1 | *1* lets bots go and look into gunshots, screams and other noises they hear. |

---

## Debug CVars

*These require **sv_cheats** 1.*

| CVar | Default | Description |
| --- | --- | --- |
| **ttt_debug_preventwin** | 0 | Prevent the round from ending (requires **sv_cheats** or **ttt_debug_actions**). |
| **ttt_debug_actions** | 0 | Let the test buttons of a test or showcase map (and **ttt_debug_preventwin**) work without **sv_cheats**. Those maps set it in their settings file, which only does so on a listen server. Achievements are off while it is on. |
| **ttt_infinite_ammo** | 0 | Keep every player's held weapon full, magazine and reserve, so it never needs reloading (requires **sv_cheats**). |
| **ttt_no_recoil** | 0 | Guns neither kick nor climb the view when fired (requires **sv_cheats**). |
| **ttt_debug_self_dna_scan** | 0 | Allow the DNA scanner to collect a sample from the local player's own body. |
