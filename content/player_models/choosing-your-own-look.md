# Choosing Your Own Look

Every player can pick a skin, or a whole player model with a skin on top of it, for each of the four built-in models (arctic, guerilla, leet and terror). Open **Player Models and Skins** from the main menu, or from the settings under Gameplay. Only the player who picks it sees it. Other players, the server and the hitboxes are not affected.

![The Player Models and Skins dialog.](images/player_models/player_looks.png)

- A look a map forces with a **ttt_playermodel** always wins. The pick only applies to a built-in model the server chose by itself.
- A pick also replaces the model and skin the server set for that slot, see the Server Defaults section.
- A server can turn picks off with **ttt_allow_client_looks 0**.
- **Random** picks a look for the built-in model, again on every round. Everyone wearing that model gets the same look that round. A random skin is any skin of the model or none. A random model is any model the slot can use (the built-in one too), always with a random skin.
- The dialog draws each model wearing its skin. **Preview colors** lets you view how the model and skin will be colored.

## What the Dialog Offers

Any folder of **models/player** can be picked for any of the four slots (a "slot" is the built-in model the server gave the player), as long as the model matches the built-in models. It has to be built the same way as them, with the same skeleton, animations and size, so it moves and holds weapons correctly. A model that does not match is not listed. The skins listed with a model are the skins in its own **skins** folder.
