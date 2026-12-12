# ttt_func_callout

A named area of the map, such as Kitchen or Upper Catwalk. Players see the name of the area they stand in above the role panel, and the name of the area under radar blips, C4 markers and detective calls. Traitors and detectives also see it as where a teammate is, in team chat lines and on team voice labels. Public chat and voice never show it.

The area is the real volume of the entity's brushes, so one entity can be an L-shaped room, and stacked floors can each have a name of their own. Texture the brushes with **AAATRIGGER**. The entity is not drawn and not solid.

| Property | Default | Description |
| --- | --- | --- |
| **Callout Name** (callout) | - | The name shown, up to 31 bytes. A zone with no name is ignored. |
| **Priority** (priority) | 0 | Where zones overlap, the higher priority wins, and on a tie the smaller zone wins. Give a small room inside a big zone a higher priority. |

**Tips**:

- Cover the space players move through. Outside every zone nothing is shown.
- Each **ttt_func_callout** is a brush model, and brush models count toward the engine's limit of 512 models. Give an area one entity with several brushes rather than an entity per brush.
- A name stays on screen for 2 seconds after a player leaves its zone, so a doorway or a gap between two zones doesn't make it flicker. It fades out over that time.
- A map can have up to 255 zones. Control characters, `%` and `"` are removed from names.
- An entity file can add, change or remove zones like any other entity.

Players can hide the HUD name with **ttt_hud_callout 0** and the names on markers with **ttt_radar_callouts 0**. Servers turn the names in team chat and team voice off with **ttt_callouts_team_comms 0**. See [TTT Classic Settings and Commands](commands.html).
