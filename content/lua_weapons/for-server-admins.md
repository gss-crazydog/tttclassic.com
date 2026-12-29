# For Server Admins

1. Add the Workshop item to your server.
2. Put `ttt_lua_weapons 1` in `server.cfg`.
3. Restart the server or change the map.

The server log lists every loaded script and every problem. Search it for `[Lua]`.

To change or turn off single weapons and equipment, create `lua_weapons.cfg` in the `ttt` folder. Each line starts with the script's file name, without `.lua`:

```
// Turn a weapon off
example_shotgun disable
// Change its price in the buy menu, 1 to 10
example_cluster_bomb price 3
// Change a value that the script reads with setting()
example_cluster_bomb bomblets 4
```

Names and values can have letters, digits and `_ - . /`, up to 32 characters. All settings of one script can have 120 characters together.

Mappers can place a Lua weapon with the `ttt_lua_weapon` entity, see the [mapping guide](mapping.html). The `disabled_equipment` setting of a map also works for Lua weapons and equipment.
