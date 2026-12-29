# Introduction

With Lua scripts you can add your own weapons and equipment to TTT Classic. Each one is a single text file. You can use your own models and sounds, or the ones that come with the game.

A script can make:

- A **weapon**: something a player holds, such as a gun, a grenade or a tool.
- **Equipment**: something a player buys and then has, such as body armor.
- **Part of a map**: a puzzle, a trap or anything else that a mapper triggers with the map's own entities. See Map Scripts in the [TTT Classic Mapping](mapping.html#map-scripts) guide.

All of them can fire bullets, throw projectiles, place items in the world, change players, and react to what happens in the game.

A few words used in this guide:

| Word | Meaning |
|------|---------|
| **Table** | A list of settings in Lua, written between `{` and `}`. |
| **Hook** | A function of yours that runs at a certain moment, such as when the player fires. |
| **Event** | Something that happened in the game, such as a death. |
| **Filter** | A function that can change or stop something before it happens. |
| **Entity** | Anything in the world: a player, a door, a dropped weapon, an item you placed. |
| **Server** and **client** | The server runs the game. The client is the game on each player's computer. |
| **Unit** | The game's measure of distance. A standing player is 72 units tall. |
