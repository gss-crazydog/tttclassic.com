# Your First Weapon

1. Copy `ttt/scripts/examples/weapons/example_carbine.lua` to `ttt/scripts/weapons/my_rifle.lua`. Use lowercase letters, digits, `_` and `-` in file names, up to 40 characters.
2. In the copy, change `weapon_name` to `weapon_my_rifle` and `name` to `My Rifle`.
3. Click Create Server. In the Gameplay tab, turn on "Lua weapons from the Workshop", then start the server.
4. Enter these lines in the console, with the name of a map in the last one:

```
sv_cheats 1
ttt_lua_dev 1
changelevel <map>
```

5. When the map has loaded, enter `ttt_give me weapon_my_rifle`.
6. Change `damage` in the file and save it. The weapon in your hands updates within about a second.

After you add a new file, model or sound, enter `changelevel` again to load it.

Two commands help while you work:

| Command | Description |
|---------|-------------|
| `ttt_lua_check my_rifle` | Checks a script and lists its mistakes. |
| `ttt_lua_reload` | Loads all changed scripts right away. |

Your editor can complete function names and point out mistakes. In VS Code, install the extension "Lua" (sumneko.lua) and add `ttt/docs/lua_weapons_meta.lua` to the setting `Lua.workspace.library`.
