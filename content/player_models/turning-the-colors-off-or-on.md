# Turning the Colors Off or On

**Most skins do not need this.** A BMP named after its texture takes the player colors exactly when the texture does. Only use the **textures** section of a skin's **info.txt** to turn the colors off for a texture that has them, or on for a texture that does not.

The player colors follow the name of the BMP, not the name of the texture it replaces. The **textures** section names the BMP for a texture, as **"<model texture>" "<BMP>"**, both without **.bmp**:

```
"info"
{
	"title"		"Red Camo"
	"textures"
	{
		"Remap1_128_191_255"	"redcamo"
		"Backpack1"				"remap2_128_191_255"
	}
}
```

- **Off:** **redcamo.bmp** replaces the Remap texture **Remap1_128_191_255**. Its name is not a Remap name, so it is drawn exactly as painted and ignores the player colors and a map's **playercolor**.
- **On:** **remap2_128_191_255.bmp** replaces **Backpack1**, which has no colors of its own. Its name is a Remap name, so its palette entries 128 to 191 take the top color and 192 to 255 the bottom color.

The BMP must still have the size of the texture it replaces, and its name can only have letters, digits, _, - and . (a period).
