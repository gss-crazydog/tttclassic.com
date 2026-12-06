# Multiple Skies

A map has one sky, the **skyname** of its worldspawn. With sky textures, different faces of the map can show different skies: a window onto a city, a cellar under a night sky, a room that opens on another world. The skies are the same six-picture sky boxes the engine already uses, from *gfx/env*.

**Setting it up**:

1. Texture a face with the sky you want from *ttt.wad*. The texture **^CITY1** shows the sky *city1*, and its picture in the editor is that sky's front. It is an ordinary texture to the compiler, so it works on any brush: a wall of the map, or a **func_wall**, **func_wall_toggle** or **func_illusionary**.
2. The sky files of a sky that is not in Half-Life go in the map's .res file, so players download them.

Each face has its own sky, so a room can have a different one on each wall, or on one half of a wall. A sky face is only seen from its front, like any other face. From behind it is not drawn. The texture **SKY** still shows the map's own sky.

**Skies in ttt.wad**, each as ^<NAME>:

| Sky | From |
| --- | --- |
| 52h03 | this game |
| blue | this game |
| blues | this game |
| BOAT | this game |
| city1 | this game |
| ghetto | this game |
| ocean | this game |
| starry | this game |
| tropical | this game |
| tropical2 | this game |
| way | this game |
| 2desert | Half-Life |
| alien1 | Half-Life |
| alien2 | Half-Life |
| alien3 | Half-Life |
| black | Half-Life |
| city | Half-Life |
| cliff | Half-Life |
| desert | Half-Life |
| dusk | Half-Life |
| morning | Half-Life |
| neb1 | Half-Life |
| neb2b | Half-Life |
| neb6 | Half-Life |
| neb7 | Half-Life |
| night | Half-Life |
| space | Half-Life |
| xen8 | Half-Life |
| xen9 | Half-Life |
| xen10 | Half-Life |

### Your own sky

A sky is six square TGA files (all the same size, up to 2048 pixels) in *gfx/env* named *<name>ft*, *bk*, *lf*, *rt*, *up* and *dn*. To use it, make a texture named **^<NAME>** (up to 15 letters in all) in your own WAD, from any picture, and use it on the faces. The name after the ^ must be the name of the files. A sky that is missing or cannot be read leaves its faces with the map's own sky, and the console says which file.

### What a named sky is, and is not

A face with a sky texture is a solid face like any other, drawn over with the sky. It seals the map as a wall does, but it does not let sunlight in, and weather does not fall through it. That is what the plain **SKY** texture does: it is the map's real sky, which lights the map from **light_environment**, lets **env_weather** fall, and shows the map's own sky.

So for a named sky in a map with sun or weather, build the sky as usual with plain **SKY** brushes, and put a non-solid **func_illusionary** inside of them, with the sky texture on the faces that show it. The sun and the rain go through the pane (give it the Opaque light flag to stop the sun), the plain **SKY** behind it still lights and seals the map, and what the player sees is the named sky.

### A sky on a brush entity

A brush entity with sky faces is a window into the sky, in any size and place, that can be switched on and off: a **func_wall_toggle** that is off has no sky, and so does an entity faded out with an **env_render**.
