# ttt_video_screen

A brush entity that plays an mp4 video with synchronized audio, such as a theater screen, a propaganda broadcast, or a security monitor showing a pre-rendered clip.

The video shows on the faces textured **TTT_SCREEN** (in ttt.wad), filling each one the way the texture is laid out on it. The other faces are drawn as normal, so the brush can be the whole TV. Maps made with the older point version of this entity still work.

Multiple **ttt_video_screen** entities can play at the same time, each with its own positional audio. Every playing screen costs decode time on the client, so keep the number of simultaneous screens and their resolution modest.

Place the video file at 

```
media/<filename>.mp4
```

 in the map's content (the same 

```
media/
```

 folder **ambient_music** uses).

The audio is positional (3D) and fades out with distance. It is silenced while the game window is in the background (alt-tabbed), the same as voice chat.

| Property | Default | Description |
| --- | --- | --- |
| **Video file name** (filename) | - | Path to the video file, relative to the media/ directory, without a file extension. MP4 only. |
| **Target when on/off** (target) | - | Fired with On when the screen starts and Off when it stops, including when a video that isn't looping reaches its end. |
| **Volume (0-10, 10 = loudest)** (volume) | 10 | Fractional values are allowed, like ambient_generic's volume. Distance falloff still applies on top of this. |

**Spawnflags**:

| Value | Default | Description |
| --- | --- | --- |
| **1** (Looping) | Off | Restarts from the beginning when playback reaches the end. Without this set, the video plays once and then the screen stops showing anything, the same as before it was ever triggered. Triggering the screen again then plays the video from the start. |
| **2** (Start Active) | Off | Begins playing automatically shortly after map start, rather than needing a trigger/Use input first. |
| **4** (Small Radius) | Off | The audio fades out at roughly 500 units. |
| **8** (Medium Radius) | On | The audio fades out at roughly 800 units. Also used when none of the radius flags are set. |
| **16** (Large Radius) | Off | The audio fades out at roughly 1250 units. |
| **32** (Not solid) | Off | Players and bullets pass through the brush. |

**Recommended video format**:

- **Container**: MP4. The video/audio codec inside is otherwise flexible. Anything the engine's bundled decoder supports will work, but H.264 video and AAC audio are the safest default for broad compatibility.
- **Resolution**: keep it modest (480p-720p is a reasonable target). Decoded frames are held uncompressed in memory, with several seconds buffered ahead for smooth playback, so higher resolutions cost meaningfully more memory and per-frame upload/GPU time. There's no hard cap, but there's a real performance cost to going bigger.
- **Aspect ratio**: the decoded frame is mapped onto the screen exactly, edge to edge, with no letterboxing or cropping of its own, so any black bars you see are in the video itself (common with 4:3 clips re-encoded into a 16:9 frame). Crop them out when you export, and make the screen face the same shape as the video so it isn't stretched.
- **Frame rate**: standard rates (24/30/60 fps) are all fine. There's no specific requirement, but a higher frame rate means more decode work per second of playback.
- **Audio track**: required. A clip with no audio track won't play, so a silent clip needs a silent audio track. Channel count is flexible: the audio is downmixed to mono automatically for positional 3D audio, so there's no benefit to shipping a multichannel/surround mix.
- **File size**: keep it reasonable. The file is downloaded by every connecting client the same way other custom content is, so a large file means a longer wait to join.
