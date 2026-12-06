# ambient_music

A point entity that plays, loops, fades out, or stops a music track for players via the client's music player.

**Multiple tracks can play at once and are mixed together**, as long as they use different filename values. Each distinct file is its own independent, concurrently-playing track. Two **ambient_music** entities that share the same filename are **not** independent: activating one while the other is already playing that file abruptly restarts it rather than mixing/crossfading, since the client tracks at most one active instance per filename. To stop or fade out one specific concurrent track, place a separate entity with command set to Stop/Fade out and the **same filename** as the track it should affect. Leaving filename blank on a Stop/Fade out entity affects **every** currently-playing track.

| Property | Default | Description |
| --- | --- | --- |
| **Music file name** (filename) | - | Path to the music file, relative to the media/ directory, without a file extension. Only MP3 files are supported. Also used to identify which track a Stop/Fade out command affects, or left blank to affect all of them (see above). |
| **Command** (command) | Play | What this entity does when it activates: Play / Play looping / Fade out / Stop. |
| **Target selector** (target_selector) | All Players | Who hears the command when this entity activates (whether by a manual trigger or by Activation Radius, below): All Players, Activator, or Radius. |
| **Radius** (radius) | 0 | Only used when Target selector is Radius. Distance in Hammer units a player must be within to hear the track. Players who come into range after the track has started still hear it, seeked to the correct elapsed offset. |
| **Activation Radius** (activation_radius) | 0 | Optional, separate from Radius. If set above 0, this entity automatically activates the first time any player comes within this many Hammer units. The player who triggers it becomes the Activator if Target selector is set to Activator. Leave at 0 to only activate this entity via a normal trigger/Use input. |
| **Volume** (volume) | 1.0 | Per-track volume from 0.0 to 1.0, only meaningful for Play/Loop. Multiplies with the listener's ttt_music_volume client cvar rather than replacing it. |

**Spawnflags**:

| Value | Default | Description |
| --- | --- | --- |
| **1** (Remove On Fire) | Off | Once this entity has activated, it stops responding to further manual triggers or Activation Radius entries. |
| **2** (Fade In) | Off | When a Play/Loop command reaches a player, whether at initial activation or later via Radius catch-up, the track fades in over about a second instead of starting abruptly. |
