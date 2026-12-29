# How a Script Is Loaded

- Weapon scripts go in `scripts/weapons/` and equipment scripts in `scripts/equipment/`.
- Players get scripts through the Steam Workshop. The server needs `ttt_lua_weapons 1`.
- While you work on a script, the game can load it straight from your `ttt` folder. This needs your own server started with Create Server, with `sv_cheats 1` and `ttt_lua_dev 1`.
- Scripts load in alphabetical order. A map can have up to 73 weapons and 32 pieces of equipment.
- Every `weapon_name` and `equipment_name` must be unique. When two scripts use the same name, the first one loads.
