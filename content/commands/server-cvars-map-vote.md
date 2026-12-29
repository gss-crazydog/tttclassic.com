# Server CVars: Map Vote

## Map Vote

Near the end of a map, players vote for the next one. For **mp_maxrounds** the vote runs in prep time, so it doesn't distract from a round: in the prep time of the round when **ttt_mapvote_rounds_before** rounds are left, counting that round. For **mp_timelimit** it starts as soon as **ttt_mapvote_minutes_before** minutes are left (at least one minute), mid-round too, and the map it chooses comes once the time has run out: a round that started before then is played out first, and no round starts after. The ballot has nominated maps first and random maps after them, plus "Extend this map" while the map may still be extended. The map with the most votes is next, and a tie is broken at random. If nobody votes, a random map from the list is next. With **ttt_mapvote_enabled** 0 the map cycle picks the next map. When the map ends, the map changes after **mp_chattime** (at least five seconds), without waiting for a key press. **ttt_mapvote_sounds** picks which announcer sounds play. An admin can start a map vote at any time with **ttt_mapvote_force**. It has no "Extend this map", and the map changes as soon as it ends.

The maps come from **ttt_mapvote_file**, one map per line with an optional minimum and maximum number of players (bots count), for example *ttt_arken 8 24*. *//* starts a comment. Without that file the map cycle is used. The current map and the last few maps played are left out. *mapvote.default.txt* is an example list of the official maps, copy it to *mapvote.txt* to use it.

A map's author can recommend a player count for it. For a map the list gives no limits, **ttt_mapvote_recommended_players** decides what that does: by default the random maps on the ballot are picked from the maps the players fit first, and every map can still be nominated. The nominate dialog shows the recommendation on each map's picture, in red when the players are outside it. The recommendations are read again on every map change, so a map added to the server is picked up.

Players nominate maps in chat before the vote starts, **ttt_nominate_per_player** each (a new one replaces their oldest). Typing a map's full name nominates it, and so does *nominate <name>*. Part of a name (*nominate ar*, or *ttt_ar* on its own) opens the nominate dialog with the matching maps, and *nommenu* opens it with every map. *noms* lists the nominations, and *cancel <map>* takes yours back. *currentmap*, *nextmap* and *timeleft* (rounds and minutes left) answer just the player who asked. These never show in chat, and a leading ! or / is fine.

Players can also rock the vote: typing *rtv* (or *rockthevote*) in chat, the **ttt_rtv** command or the button in Player Tools asks for a new map. Once **ttt_rtv_ratio** of the human players have, the map vote starts without "Extend this map", and the map it picks comes when the round being played ends. Once the map vote has run on a map, rock the vote is closed until "Extend this map" wins a vote. If nobody votes, the map stays. Rock the vote opens **ttt_rtv_wait** minutes into a map.

| CVar | Default | Description |
| --- | --- | --- |
| **ttt_mapvote_enabled** | 1 | Vote for the next map near the end of each map. |
| **ttt_mapvote_rounds_before** | 2 | Vote in the prep time of the round when this many rounds are left, counting that round (*1* is the last round). *0* votes after the last round. |
| **ttt_mapvote_minutes_before** | 3 | With **mp_timelimit**, vote as soon as this many minutes are left (at least one minute), mid-round too. The map the vote chooses comes once **mp_timelimit** runs out. A round that started before then is played out. |
| **ttt_mapvote_options** | 5 | Maps on the ballot (2 to 7, one less while "Extend this map" is offered). |
| **ttt_mapvote_duration** | 30 | Seconds the map vote runs (10 to 120). |
| **ttt_mapvote_file** | mapvote.txt | The map list. The map cycle is used when the file is missing or empty. |
| **ttt_mapvote_exclude_recent** | 3 | Leave this many of the last maps played off the ballot. |
| **ttt_mapvote_recommended_players** | 1 | What a map author's recommended player count does for a map the map list gives no limits. *0* ignores it, *1* puts maps the players fit on the ballot first (every map can still be nominated), *2* treats it like the list's limits, except that other maps still fill a ballot that would have fewer than 2 maps without them. Bots count. |
| **ttt_mapvote_max_extends** | 1 | How many times one map can be extended. *0* never offers it. |
| **ttt_mapvote_extend_rounds** | 3 | Rounds an extension adds, with **mp_maxrounds**. |
| **ttt_mapvote_extend_minutes** | 15 | Minutes an extension adds, with **mp_timelimit**. |
| **ttt_mapvote_sounds** | 31 | Announcer sounds to play, added up: 1 get ready, 2 countdown, 4 vote start, 8 result, 16 map change. *0* plays none. |
| **ttt_nominate_enabled** | 1 | Players can nominate maps for the ballot. |
| **ttt_nominate_max** | 3 | Most nominations in all. |
| **ttt_nominate_per_player** | 1 | Nominations one player can have. Past this, their oldest nomination makes room for the new one. |
| **ttt_rtv_enabled** | 1 | Players can rock the vote by typing *rtv* in chat, with **ttt_rtv** or in Player Tools. |
| **ttt_rtv_ratio** | 0.6 | Share of the human players who must type *rtv*. At least one. |
| **ttt_rtv_wait** | 3 | Minutes into a map before *rtv* opens. |
