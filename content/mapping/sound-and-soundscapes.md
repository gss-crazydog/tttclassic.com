# Sound & Soundscapes

TTT Classic includes a wholly new, Source-style soundscape system layered on top of GoldSrc's simple **env_sound**. Eight entities make up the system:

- **env_soundscape**: The main entity. Plays a soundscape definition based on radius and line-of-sight.
- **env_soundscape_proxy**: Inherits its settings from a master **env_soundscape**, useful for repeating the same ambience in several spots without redefining it.
- **env_soundscape_triggerable**: Like **env_soundscape** but with no automatic activation. Only starts when a **trigger_soundscape** volume is entered.
- **trigger_soundscape**: A brush volume that activates a linked env_soundscape_triggerable.
- **trigger_soundscape_stop**: A brush volume that stops all active soundscapes for anyone who touches it.
- **ambient_music**: A separate, simpler system for playing full music tracks (not layered ambience) via the client's music player.
- **ttt_loudspeaker** and **ttt_loudspeaker_target**: Relays players' voice chat from a pickup zone out to a network of scattered relay points, PA-speaker style.

The soundscape file format itself. How to define the "warehouse.ambient" style rules these entities reference. Is documented in the **env_soundscape** section.
