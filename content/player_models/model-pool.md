# Model Pool

The models and skins a round picks from are listed in **playermodels.cfg** in the **ttt** folder. The game makes it from **playermodels.default.cfg** the first time it runs, and an update never overwrites it. The default lists the four built-in models with no skins, which is the same as having no list. **ttt_playermodel_mode** says how the list is used: 1 gives everyone the same model and skin each round, 2 gives every player their own, spread as evenly over the list as the number of players allows.

One model folder of **models/player** per line, then the skins it may wear:

```
arctic                 default skin (or ttt_default_skin_arctic when the server sets one)
leet  *                any skin leet has, or the default skin
terror  ice default    ice or the default skin
gign                   a model that comes with the game
mymodel  red blue      a model of the server, with two of its skins
```

- Everything after a **#** is a comment. A skin word is a folder of **models/player/<model>/skins**, `*` is every skin the model has plus the default skin, and **default** is the model as it is painted. Each round picks one of them at random.
- Models and skins that come with the game are on every player's computer, so they cost the server nothing. Everything else in the file is precached when a map loads and downloaded by every player who joins, whether a round picks it or not. A map can use 127 skins in all, the ones of this list included.
- A model must fit the skeleton of the built-in models like a player's own pick (see the Choosing Your Own Look section). Where it does not, players see a built-in model, without the skin, and the console says why. On the server players still wear a built-in model, so the hitboxes and animations do not change.
- Up to 31 models besides the four built-in ones. The chicken and **hguerilla** can not be used.
- A built-in model that **ttt_default_model_<model>** replaces is drawn as the replacement, with its **ttt_default_skin_<model>**, and the skins on its line are not used.
- The file is read when a map loads, so a change takes effect on the next map. A line that can not be used is skipped and the server log says why. The log also lists the models in use and the model each round picked.
- A **ttt_playermodel** of the map still wins over the list.
- A player's own pick for the built-in model a player is kept on still applies on top. With **ttt_allow_client_looks 0** every player sees the server's model and skin.
