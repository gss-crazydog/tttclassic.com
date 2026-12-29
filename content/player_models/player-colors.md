# Player Colors

The body of most player models is a "Remap" texture. Its name, **Remap<id>_<a>_<b>_<c>**, says which palette entries follow the player color:

- Entries below **a** never change.
- Entries **a** to **b** take the top color of the player.
- Entries **b + 1** to **c** take the bottom color.

The older **DM_Base** texture works the same way with fixed ranges: 160 to 191 for the top color and 192 to 223 for the bottom color.

The color keeps the shading of each palette entry, so folds and seams stay. A skin of a Remap texture should paint the parts that follow the player color with the palette entries of those ranges, like the original texture does. A skin that wants fixed colors on a Remap texture either uses only palette entries below **a**, or turns the colors off as in the Turning the Colors Off or On section.

## Custom Colors

A map's **ttt_playermodel** can give a model any color, not only one of the hues the round colors use. Its **playercolor** keyvalue is a red green blue color (a color picker in the editor). It paints the Remap and **DM_Base** ranges of the model's textures, the same ranges the player color uses, and keeps the shading of the texture, so folds and seams stay. It works on a stock model and on a skin that keeps its Remap ranges. With no custom color the player keeps the color they have anyway.

Top and bottom get the same color unless the entity also sets **playerbottomcolor**, a second color for the bottom range (**b + 1** to **c**). Leave it empty and the bottom follows the **playercolor**. A bottom color without a **playercolor** keeps the top of the player, and with neither set the player keeps both of their colors. No stock model paints its bottom range, so the bottom color only shows on a skin or model that does. **colorskin** 0 ignores both colors. See **ttt_playermodel** in the [TTT Classic Mapping](mapping.html) guide for its keyvalues.

## Keeping a Skin's Own Colors

A skin that should always look the way it was painted, whatever the color, is set with **colorskin** 0 ("Use skin as painted") on the **ttt_playermodel**. No color is applied to it at all: the Remap ranges of its textures, and of the model textures the skin does not replace, are drawn as they are, and **playercolor** and **playerbottomcolor** are ignored. It only does something when **playerskin** names a skin the model has. Without a skin the model is colored as usual.

A skin that is shared with maps that do color it should still keep its fixed colors in the palette entries below **a**, so they survive the coloring.
