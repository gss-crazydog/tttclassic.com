# Server CVars: Gags, Kicks & Bans

## Gags

Admins can silence a disruptive player's chat (*a*, covers both say and say_team) and/or voice comm (*b*) with **ttt_gag** <nick/#userid> [time] [flags] (online players), **ttt_addgag** <authid> [time] [flags] (works for offline players too), and **ttt_ungag** <nick/#userid/authid>. Flags are combinable, e.g. *ab* gags both. Gags are stored in *ttt_gags.dat*, keyed by SteamID, and persist across reconnects and server restarts. Admins can't gag or ungag other admins. The server console can target anyone.

| CVar | Default | Description |
| --- | --- | --- |
| **ttt_gag_time** | 0 | Default gag duration in seconds when **ttt_gag**/**ttt_addgag** is used without an explicit time. 0 = permanent. |
| **ttt_gag_flags** | ab | Default gag flags when **ttt_gag**/**ttt_addgag** is used without explicit flags. |

---

## Kicks & Bans

Admins can remove a player with **ttt_kick** <nick/#userid> [reason] or **ttt_ban** <nick/#userid> <minutes> [reason], where 0 minutes is a permanent ban. Both announce the action in chat. Bans use the engine's own ban list, the same one the karma auto-ban uses. Permanent bans are written to *banned.cfg* (which *server.cfg* execs), so they survive a restart. Timed bans only last until the server restarts. Remove a ban with the engine's **removeid** <authid>, and list bans with **listid**. Banning a bot just kicks it. LAN players can't be banned, because they all share one authid. Like gags, admins can't kick or ban other admins. Admins can also run all of these from the scoreboard by right-clicking a player.
