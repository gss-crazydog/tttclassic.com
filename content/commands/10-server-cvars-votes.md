# Server CVars: Votes

## Votes

Players can vote to gag, kick or ban a player: right-click them on the scoreboard and pick an option under **Vote to Gag**, **Vote to Kick** or **Vote to Ban**, or use **ttt_callvote** gag, kick or ban. Vote banning is off by default. The vote shows on everyone's HUD, and players vote with F1 (yes) and F2 (no). The caller counts as a yes vote, bots never vote, and the player the vote is about can't vote on it. Not voting counts as no. A vote always runs its full time and is only decided when it ends, since players can still change their vote. A kick vote is cancelled if the player leaves, a gag or ban vote keeps going and gags or bans their SteamID if it passes. A gag that a vote gave can be lifted by another vote, **Vote to Ungag** on the scoreboard or **ttt_callvote** ungag. It is allowed whenever gag votes are and passes by the gag vote's ratio and minimum. A gag an admin gave, or added to, can only be lifted by an admin. An admin can cancel a running vote with **ttt_vote_cancel**. An admin can ask the players whether to change to one map with **ttt_vote_map** <map> (also in the TTT Server Tools dialog), and if more vote yes than no, the map changes as soon as the vote ends. When the map would end while a vote runs, the map change waits for the vote to finish. No vote can be called, and rock the vote can't be typed, while another vote runs, while the map vote is being announced, or once the map is changing.

| CVar | Default | Description |
| --- | --- | --- |
| **ttt_vote_duration** | 30 | Seconds a vote runs (10 to 120). |
| **ttt_vote_result_time** | 10 | Seconds a vote's result stays on the HUD after it ends (0 to 255). |
| **ttt_vote_cooldown** | 60 | Seconds after a vote ends before a non-admin can call another. Kept across map changes. |
| **ttt_vote_caller_cooldown** | 300 | Seconds after a non-admin calls a vote before they can call another. Kept across reconnects and map changes. |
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
| **ttt_votegag_enabled** | 1 | Allow vote gagging, and voting to lift a gag a vote gave. |
| **ttt_votegag_ratio** | 0.6 | Share of everyone who can vote that must vote yes to gag. |
| **ttt_votegag_min_yes** | 2 | Fewest yes votes a gag needs, however few players can vote. |
| **ttt_votecvar_enabled** | 1 | Allow voting to change a server setting. See Voting on Settings below. |
| **ttt_votecvar_ratio** | 0.6 | Share of everyone who can vote that must vote yes to change a setting. |
| **ttt_votecvar_min_yes** | 2 | Fewest yes votes a setting change needs, however few players can vote. |
| **ttt_votecvar_admins_any** | 1 | Admins can also vote on a setting that is not in the list file. The settings that are never allowed still are not. |
| **ttt_votecvar_file** | vote_cvars.cfg | The file that lists the settings players can vote on. Read when a map loads. |

### Voting on Settings

Players can vote to change a server setting, for example to turn karma off. Type **!vote ttt_karma** in chat (a leading / works too), run **ttt_callvote cvar ttt_karma**, or use **Turn a setting on or off** and **Change a number setting** in Player Tools. The vote uses the same F1 and F2 keys, timing and cooldowns as the other votes, and passes when yes votes reach **ttt_votecvar_ratio** of everyone who can vote and at least **ttt_votecvar_min_yes**.

- **!vote <setting>** flips an on/off setting. **!vote <setting> <value>** sets it. A value is a number, or on, off, yes, no, true, false, enable or disable. **!votelist** prints what can be voted on, with the current values, in the console.
- Text that only starts with the word "vote" is ordinary chat. It only counts as a command when the next word is a setting, or the text starts with ! or /.
- What players can vote on is the file named by **ttt_votecvar_file** (**vote_cvars.cfg** in the game folder, copied from vote_cvars.default.cfg the first time and never overwritten by updates). One setting per line, # starts a comment. **ttt_karma** is an on/off setting, and **ttt_damage_multiplier 0.5 2** allows a number from 0.5 to 2. The file is read when a map loads. A line that is wrong, or names a setting that does not exist or holds text, is skipped and written to the server log.
- Admins can also call a vote on a setting that is not in the file (a server setting that holds a number), with any number, unless **ttt_votecvar_admins_any** is 0.
- Nobody can vote on passwords, sv_cheats, sv_lan, any ttt_vote setting, debug or cheat settings, ttt_crash_reports and ttt_server_diagnostics.
- A vote that passes while a round is being played changes the setting when that round ends, so the round finishes under the rules it started with. The chat says so when it passes and again when the change is made. In the preparation phase, while waiting for players and after a round, it changes at once.
- The vote changes the running server's value and does not write server.cfg. When the map changes, every setting a vote changed goes back to its value from before the vote, and then the configs run as usual. A setting an admin or a config changed again after the vote keeps that value. A change still waiting for the round to end when the map changes is dropped. A text setting can't be voted on.
