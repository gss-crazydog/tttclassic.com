# Introduction

This guide covers custom player models and skins in TTT Classic: making a skin for a player model, how skins take the player colors, picking the models and skins you see yourself, setting them for everyone on a server you host, and importing a Counter-Strike 1.6 or Half-Life player model.

## Models and Skins

- A **player model** is a **.mdl** file in its own folder, **models/player/<name>/<name>.mdl**. A custom model can be drawn in place of one of the four built-in models (arctic, guerilla, leet and terror) as long as it is built like them.
- A **skin** replaces some or all of the textures of a player model. It does not need a new **.mdl**, only textures that fit the model's existing UV layout.

## Who Decides What a Player Wears

- A map decides what every player wears with a **ttt_playermodel** entity, and that always wins. See the TTT Classic Mapping guide for its keyvalues.
- Where a map does not, a server can replace each built-in model or give it a skin. See the Server Defaults section.
- On top of that, each player can pick a skin or a whole player model for what they see themselves. See the Choosing Your Own Look section.

Corpses wear the skin of the player they were.

Models and skins in a Workshop addon work the same way, the **models** folder of an addon is already mounted.
