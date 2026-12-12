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
| **ttt_infinite_ammo** | 0 | Keep every player's held weapon full, magazine and reserve, so it never needs reloading (requires **sv_cheats**). |
| **ttt_no_recoil** | 0 | Guns neither kick nor climb the view when fired (requires **sv_cheats**). |
| **ttt_debug_self_dna_scan** | 0 | Allow the DNA scanner to collect a sample from the local player's own body. |
