# Server Defaults

Each round every player wears one of the four built-in models (arctic, guerilla, leet and terror), picked at random, unless the server lists other models in its model pool (see the Model Pool section). A server can have each of them drawn as another model, with a skin, or both, for every player:

```
ttt_default_model_arctic "mymodel"
ttt_default_skin_terror "ice"
```

A game you host from **Create Server** sets them on the **Player Models** tab, which lists every model and skin you have, Workshop addons included. Changing them while you host loads the map again.

- **ttt_default_model_<model>** is a folder of **models/player**. Empty keeps the built-in model. The model must be at **models/player/<name>/<name>.mdl**, a path of at most 63 characters, and the name can only have letters, digits, _, - and . (a period). Players download it from the server like any other model, including a **<name>t.mdl** texture file.
- Only the look changes. On the server the players still wear the built-in model, so the hitboxes, the animations and a **ttt_logic_player_model** check are those of the built-in model. The replacement must match the built-in model the same way a player's own pick does (see the Choosing Your Own Look section). Where it does not, players see the built-in model, without the skin, and the console says why.
- **ttt_default_skin_<model>** is a skin of the model that slot is drawn as (the replacement, if there is one). Empty is no skin. The skin is colored with the round color like a stock model.
- They are read when a map loads, so a change takes effect on the next map. A value that can not be used is ignored and the server log says why.
- A **ttt_playermodel** of the map still wins over them.
- A player's own pick for that slot still applies on top. With **ttt_allow_client_looks 0** every player sees the server's model and skin.

A map can use at most 127 different skin names at once, the skins of the server defaults included. A skin that goes over is left out, and the server log says so.
