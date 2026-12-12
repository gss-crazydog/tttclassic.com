# The info.txt File

A model or a skin can have an **info.txt** in its folder, which is optional:

```
models/player/<model>/info.txt
models/player/<model>/skins/<skin>/info.txt
```

It gives the name and the author the Player Models and Skins dialog shows. Without it the folder name is the name. The text is shown exactly as written, except that a leading # and any & are dropped. A skin's **info.txt** can also have a **textures** section, see the Turning the Colors Off or On section.

```
"info"
{
	"title"		"Arctic Frost"
	"author"	"Someone"
}
```

A server sends it along with a model or skin it uses (a map's **ttt_playermodel** or a server default), so players who download it see its name in the dialog and get the skin's **textures** section. The dialog draws the model itself, wearing the skin, so no picture is needed.

## Limits

The dialog only lists what is inside these limits, so it can not set a bad value. A file outside them is left out and the console says why.

| What | Limit |
| --- | --- |
| Model folder and skin folder names | Letters, digits, _, - and . only, and not starting with . |
| Model path **models/player/<name>/<name>.mdl** | At most 63 characters, so the folder name is at most 22 |
| Skin file path **models/player/<model>/skins/<skin>/<texture>.bmp**, for the longest file in the folder | At most 63 characters, the same limit a map's skin has |
| **title** and **author** of an **info.txt** | Cut off after 32 bytes |

The skin BMPs must also match the size of the texture they replace. A texture that does not is skipped when drawn and the console says so.
