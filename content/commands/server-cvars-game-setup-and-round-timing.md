# Server CVars: Game Setup & Round Timing

## Game Setup

| CVar | Default | Description |
| --- | --- | --- |
| **ttt_minimum_players** | 4 | Minimum connected players required before a round will start. |
| **ttt_waiting_enabled** | 1 | When below **ttt_minimum_players**, enter a "waiting for players" phase (players can freely fight and auto-respawn) instead of just idling until enough players join. A one player server (**maxplayers 1**) always stays in this phase as free roam, unless **ttt_minimum_players** is 1. |
| **ttt_waiting_respawn_time** | 5 | Seconds after dying before a player automatically respawns during the waiting phase. |
| **ttt_waiting_item_respawn_time** | 30 | Seconds between checks that respawn a weapon spawner's item during the waiting phase, if it was picked up. |
| **ttt_waiting_grace_time** | 20 | Once **ttt_minimum_players** is reached, extra seconds to keep waiting before the first round actually starts. |
| **mp_maxrounds** | 6 | Number of rounds played per map before the map rotates. |
| **mp_timelimit** | 75 | Maximum minutes per map. The map changes after the current round ends once this limit is reached. |
| **mp_chattime** | 10 | Seconds of chat time shown after a map ends before the next map loads. |
| **motdfile** | motd.txt | The Server Info players see when they join, see below. |

### Server Info

The file named by **motdfile** (in the *ttt* folder) is shown to each player when they join and on every map change, and again from the **Server Info** button on the pause menu. The game makes *motd.txt* from *motd.default.txt* when it is missing, so edit *motd.txt*. It can be one of three things:

- A web address on its own (*https://example.com/motd.html*), which loads that page.
- HTML, when the file has HTML tags in it (*<p>*, *<br>*, *<b>* and so on). It can be a whole page or just a few tags.
- Text in the same markup as a map's info pages: *---* for a new page, *# Heading*, *- bullet*, ***bold*** and `[color=red]...[/color]`. See the Map Info section of the TTT Classic Mapping guide.

Only the first 1536 bytes are sent, so use a web address for anything longer. Links and pop-ups in an HTML message open in the Steam overlay, and only web addresses (*http://*, *https://*) are followed. Players without Steam's browser, or with **ttt_info_html 0**, see the text of an HTML message, or the web address.

---

## Round Timing

| CVar | Default | Description |
| --- | --- | --- |
| **ttt_preptime_seconds** | 30 | Duration in seconds of the preparation phase before a round starts. |
| **ttt_posttime_seconds** | 30 | Duration in seconds of the post-round phase after a round ends. |
| **ttt_roundtime_minutes** | 10 | Round duration in minutes. Only used when Haste Mode is disabled. When Haste Mode is active, the timer is set by **ttt_haste_starting_minutes** instead. 0 = no time limit, with or without Haste Mode: the round only ends when a side wins, and the HUD shows no timer. |
| **ttt_idle_limit** | 180 | Seconds of inactivity before a player is moved to spectator. |
| **ttt_idle_strikes_probation** | 2 | Each move to spectator for idling is a strike, kept by Steam ID until the map changes. At this many strikes the player is on probation: not picked as Traitor or Detective, and a shorter idle limit. Every round played without the idle warning removes a strike. 0 disables probation. |
| **ttt_idle_probation_rounds** | 2 | Rounds of probation, counting only rounds played without the idle warning. |
| **ttt_idle_probation_limit_scale** | 0.5 | Multiplier on **ttt_idle_limit** while on probation. 1 keeps the normal limit. |
| **ttt_idle_strikes_lock** | 3 | At this many idle strikes the player must spectate until the map changes. 0 disables it. An admin can clear a player's strikes with **ttt_idle_reset**. |

---

## Haste Mode

*In Haste Mode, the round timer starts short and extends each time any player dies. Only traitors can see the haste timer when the initial timer runs out. Innocents and detectives do not know how much time is left.*

| CVar | Default | Description |
| --- | --- | --- |
| **ttt_haste** | 1 | Enable Haste Mode. 0 = disabled, 1 = enabled. When disabled, **ttt_roundtime_minutes** controls round length instead. |
| **ttt_haste_starting_minutes** | 5 | Starting round duration in minutes when Haste Mode is active. The timer counts down from this value at round start. |
| **ttt_haste_minutes_per_death** | 0.5 | Minutes added to the haste timer each time any player dies (traitor, innocent, or detective). Only traitors can see this timer extend. |
