# Translations

Players see the game in their own language. Your script's texts can follow it too. Write a token in place of the text, a `#` followed by letters, digits and `_`, and put the text of each language in a file of your own.

```lua
name = "#MYNAME_RIFLE_NAME",
help = { primary = "#MYNAME_RIFLE_HELP" },
```

A token works in every text players see:

- `name`, the `help` texts, the `description` of `shop`, the `label` of an attack and of your own ammo type
- the `name` and `hint` of a placed item, and `set_hint`
- `notify`, `show_text`, and the title, lines and buttons of `show_page`

To put values into a text, give a table with the token first. Each `%s` or `%d` of the translation takes the next value, up to 8. A value can be a number, a text, `"{use}"` for the player's use key, or a token, which is translated too.

```lua
item:set_hint({ "#MYNAME_MINE_HINT", "{use}", item.state.charges })
player:notify({ "#MYNAME_STOLE", "#TTT_HSTATION_NAME" })
```

The tables work for the texts in the last two points of the list above. A table makes the limit of a text 40 characters longer, for the token. In `notify`, the limit stays 150.

The tokens of the game, such as `#TTT_HSTATION_NAME`, work too. They are in `ttt/resource/ttt_english.txt`.

**Your own translations** go in `resource/lua/`, one file per language, named after your script: `my_rifle_english.txt` for `my_rifle.lua`, then `my_rifle_german.txt` and so on. The languages are `english`, `brazilian`, `czech`, `french`, `german`, `italian`, `japanese`, `korean`, `latam`, `polish`, `russian`, `schinese`, `spanish`, `swedish`, `tchinese`, `turkish` and `ukrainian`. A player whose language has no file of yours sees the English text.

```
"lang"
{
	"Language"	"English"
	"Tokens"
	{
		"MYNAME_RIFLE_NAME"	"Marksman Rifle"
		"MYNAME_RIFLE_HELP"	"shoot"
		"MYNAME_MINE_HINT"	"Hold %s to pick it up. %d charges left."
	}
}
```

- Save the files as UTF-8. The game's own files are UTF-16, which works as well.
- `\n` starts a new line, `\"` is a quote.
- Tokens are shared by all scripts and the game. A token the game or another script already has keeps their text, so start your tokens with a name of your own.
- After you change a translation, enter `changelevel` to load it.

`example_medkit.lua` is translated this way. Its files are `ttt/resource/lua/example_medkit_english.txt` and `example_medkit_german.txt`.
