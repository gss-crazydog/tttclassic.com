# Limits

Scripts are safe to run. They can use only the functions in this guide, within these limits:

| What | Limit |
|------|-------|
| Size of a script file | 256 KB |
| Projectiles at a time | 32 per script |
| Placed items at a time | 32 per script |
| Looping sounds at a time | 32 per script |
| Waiting `after` functions | 64 per script |
| New projectiles and items | 20 a second per script |
| Messages to players | 20 a second per script |
| Effects | 30 a second per script |
| Marks from `fx.mark` | 100 a second per script, and the newest 1024 are shown |
| Bullets from `bullets.fire` | 200 a second per script |
| Flames | 100 on the map |
| Damage of one hit | 1000 |
| Radius of `damage.radius` | 2048 units |
| Items in the shop | 60, including the game's own |

- These count as messages: `net.send`, `notify`, `show_text`, `show_marker`, `highlight`, `set_vision`, `blind`, `fade_screen`, `shake_screen`, `press`, `add_credits`, `give_ammo`, and giving a passive item with `give_item`.
- A number outside its range is changed to the nearest allowed one.
- A script that fails 10 times, or takes too long to run, is turned off until the next map. The server log says why.
