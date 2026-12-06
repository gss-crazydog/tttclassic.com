# 3D Skybox

A 3D skybox is one big model that stands in for the distance: a landscape, a city, mountains. It sits outside the map, beyond the SKY faces, and is drawn over the sky image. Make it an **env_model** and give it a targetname that starts with **skybox_**, for example **skybox_world**. No other setting is needed. The server then sends the model to every player wherever they stand, and the client draws it without any lighting.

**Setting it up**:

1. Build the map with a sealed shell of SKY brushes, as for any outdoor map.
2. Place the **env_model** with the **skybox_** targetname and pick the model. Put its origin inside the sealed map. A point entity in the void leaks the map.
3. Raise **MaxRange** in the worldspawn so the far end of the model is still within view distance.

**Making the model**:

- The model is drawn exactly as its textures are painted. It gets no light and no shadows, so paint the brightness you want (a dim night, a bright day) into the textures. Texture flags for chrome, additive and flat shading have no effect. Masked textures work.
- Both sides of every triangle are drawn, so the winding of the faces does not matter.
- Model the landscape starting at the sky faces and going outwards. Terrain that overlaps the inside of the map fights with the map's own geometry and flickers.
- Give the model a bounding box that covers its whole extent. The client drops the model as soon as the box is off screen.
- A studio model draws at most 2048 vertices and about 250 normals per body part, and 32 body parts at once. To make a bigger model, split it into several body parts.
- Textures are 8 bit and up to 512x512. A single large ground texture stretched over the terrain is cheaper than many small ones, and keeps the look consistent.
- Keep the model simple, since it is drawn every frame for everyone. A few thousand triangles are plenty for distant terrain.

**Good to know**:

- The engine keeps studio models cached across a level change. After you change the .mdl, restart the game to see it.
- When an **env_fog** is on, the skybox fades into the fog with everything else. Don't give that fog the Sky Not Fogged flag, the sky would be drawn over the 3D skybox models.
