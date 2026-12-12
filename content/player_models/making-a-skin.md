# Making a Skin

Put 8-bit BMP files in a folder named after the skin, next to the model:

```
models/player/<model>/skins/<skin>/<texture name>.bmp
```

- **<model>** is the model folder, for example **leet**, **terror**, **guerilla** or **arctic**.
- **<skin>** is the name of the skin, which a map uses in **ttt_playermodel** together with the model. Skins of different models are separate even if they have the same name.
- Each BMP replaces the model texture with the same name. Write the name in lowercase, so the texture **RemapL_160_255_255.bmp** is replaced by **remapl_160_255_255.bmp**. The case matters on Linux.
- The BMP must be an uncompressed 8-bit (256 color) BMP with exactly the size of the texture it replaces.
- A texture without a file keeps its normal look, so a skin can be a single file.
- A tool like Crowbar or Half-Life Model Viewer shows the texture names of a model and exports the originals to paint over.

## Keep It Short

The whole path of every BMP, **models/player/<model>/skins/<skin>/<texture>.bmp**, can be at most 63 characters, so a skin with long texture names or on a long model name has even less room. A skin that goes over is left out, and the console or server log says which path was too long.

To give a skin a title and an author, and to turn the player colors off or on for a texture, see The info.txt File and Turning the Colors Off or On sections.
