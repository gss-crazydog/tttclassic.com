# Server CVars: Voice & Chat

## Voice & Chat

| CVar | Default | Description |
| --- | --- | --- |
| **ttt_limit_spectator_voice** | 1 | Prevent dead players from using voice chat to communicate with living players. Automatically forced on when **ttt_detective_mode** is active. |
| **ttt_limit_spectator_chat** | 1 | Prevent dead players from using text chat to communicate with living players. Automatically forced on when **ttt_detective_mode** is active. |
| **ttt_voice_max_distance** | 1024 | Maximum distance (in game units) at which proximity voice chat can be heard. 0 = disable spatial proximity entirely (all voice is heard globally at full volume). |
| **ttt_voice_max_occ_thickness** | 512 | Maximum cumulative wall/obstacle thickness (in game units) that voice can travel through before being silenced by occlusion. |
| **ttt_voice_override_map_settings** | 0 | Let **ttt_voice_max_distance**/**ttt_voice_max_occ_thickness** above override a map's own worldspawn **MaxVoiceRange**/**MaxVoiceWallRange** keys. When disabled (default), a map that sets those keys always wins over the settings above. |
| **ttt_voice_drain** | 0 | Enable voice drain: players have a voice meter that depletes while speaking and recharges while silent. When the meter empties, the player's microphone is cut off until it recharges. |
| **ttt_voice_drain_normal** | 0.2 | Voice meter drain per game tick for normal players while speaking (requires **ttt_voice_drain** 1). The meter runs from 0 to 1. At 0 the mic is cut off. |
| **ttt_voice_drain_admin** | 0.05 | Voice meter drain per game tick for admin players while speaking (requires **ttt_voice_drain** 1). Admins deplete their meter more slowly. |
| **ttt_voice_drain_recharge** | 0.05 | Voice meter recharge per game tick while the player is not speaking (requires **ttt_voice_drain** 1). |
| **ttt_voice_disable_prep** | 0 | Disable all voice chat during the preparation phase. |
| **ttt_voice_disable_postround** | 0 | Disable all voice chat during the post-round phase. |
| **ttt_text_chat_falloff** | 1 | Enable proximity-based text chat falloff. The further the reader is from the speaker, the more letters in local/public chat messages are replaced with periods. Team chat and dead/living chat are never affected. |
| **ttt_text_falloff_power** | 1.0 | Exponent controlling how text chat legibility falls off with distance beyond the deadzone (**ttt_text_falloff_deadzone**). 1.0 = linear falloff, 2.0 = quadratic (less legible at range). Lower values keep chat legible for longer. |
| **ttt_text_falloff_min_clarity** | 0.2 | Minimum fraction of characters that remain legible even at maximum chat distance (**ttt_voice_max_distance**). 0 = fully redacted at max range. |
| **ttt_text_falloff_deadzone** | 400 | Distance (in game units) within which text chat is always fully legible. Falloff only begins being applied beyond this range, up to **ttt_voice_max_distance**. |

---

## Voice System

*TTT Classic includes a custom Voice system that replaces the default GoldSrc voice system.*

| CVar | Default | Description |
| --- | --- | --- |
| **ttt_steam_voice** | 1 | Enable the Steam Voice system. 0 = use default GoldSrc voice chat instead. |
| **ttt_steam_voice_port** | 27030 | UDP port for direct voice traffic. Must be open on the server when using protocols 0 or 2. |
| **ttt_steam_voice_sample_rate** | 11025 | Audio sampling rate in Hz for Steam voice (range: 8000–48000). Higher values improve quality but increase bandwidth. |
| **ttt_steam_voice_protocol** | 1 | Network protocol for voice packets. 0 = direct UDP (works without Steam). 1 = Steam P2P relay (routes through Steam servers. Requires a Steam-networking local server). 2 = Steam Direct IP via SteamNetworkingSockets (requires Steam connection). |
| **ttt_steam_voice_positional** | 1 | Enable 3D spatial positioning for Steam Voice. When enabled, voices come from the direction of the speaker in the world. |
| **ttt_steam_voice_positional_force_living** | 0 | Keep voice positional (3D) for living, non-traitor-voice speakers even outside the active round (prep/post-round). |
| **ttt_steam_voice_min_volume** | 0.2 | Minimum volume scale for proximity voice at maximum distance. 0 = fully silent at max range. |
| **ttt_steam_voice_falloff_power** | 2.0 | Exponent controlling how voice volume falls off with distance. 1.0 = linear falloff, 2.0 = quadratic (quieter at range). Lower values keep voices audible for longer. |
| **ttt_steam_voice_nonpositional_scale** | 0.6 | Volume multiplier applied to non-positional (global) voice, such as traitor team chat or spectator voice. |
| **sv_voice_loopback** | 0 | When enabled, each player hears their own voice played back to them when they speak (useful for testing microphone levels). |
| **ttt_steam_net_host_alerts** | 1 | On a listen server, show the host a red HUD alert when a Steam networking connection (voice P2P/Direct-IP transport) fails to accept or drops unexpectedly. No effect on dedicated servers. |
