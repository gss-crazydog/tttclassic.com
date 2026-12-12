# Player Colors

The body of most player models is a "Remap" texture. Its name, **Remap<id>_<a>_<b>_<c>**, says which palette entries follow the player color:

- Entries below **a** never change.
- Entries **a** to **b** take the top color of the player.
- Entries **b + 1** to **c** take the bottom color.

The older **DM_Base** texture works the same way with fixed ranges: 160 to 191 for the top color and 192 to 223 for the bottom color.

The color keeps the shading of each palette entry, so folds and seams stay. A skin of a Remap texture should paint the parts that follow the player color with the palette entries of those ranges, like the original texture does. A skin that wants fixed colors on a Remap texture either uses only palette entries below **a**, or turns the colors off as in the Turning the Colors Off or On section.

A map can give a model any color with the **playercolor** and **playerbottomcolor** keyvalues of **ttt_playermodel**, or draw a skin exactly as painted with **colorskin**. See the TTT Classic Mapping guide.
