# Content Folder Structure

The **Browse...** button next to Content Folder and Preview Image is rooted at your **TTTClassic** install folder, the same folder that contains the **ttt** folder, so stage your addon's files somewhere inside it before publishing.

The Content Folder should contain all the files for your addon, structured as if they could be drag-and-dropped into the "ttt" folder.

```
ttt_rooftops/
├── maps/
│   ├── ttt_rooftops.bsp
│   ├── ttt_rooftops.png
│   └── ttt_rooftops.res
├── models/
│   └── water_tower.mdl
├── sound/
│   └── rooftops/
│       └── wind.wav
└── rooftops.wad
```
*A content folder for a map addon, laid out like the ttt folder.*

Whatever is directly inside the folder you choose becomes the root of your addon once it's mounted into someone's game. Only specific folder names and file types are allowed to keep addons from mounting anything unexpected.

## Allowed Subfolders

- models
- sound
- sprites
- resource
- maps
- media
- gfx
- logos
- scripts
- overviews

Anything inside one of these folders is mounted regardless of file extension. Folders with any other name are ignored entirely.

## Loose Files at the Content Folder Root

A file placed directly at the root of your content folder, not inside one of the subfolders above, is only mounted if its extension is .wad.

## Preview Images

Preview images are chosen the same way, browsing to a .png or .jpg file. They're cached separately and aren't part of your addon's mounted content.

## Maps

A map addon needs nothing beyond its **.bsp**, and any accompanying **.res** or overview files, inside a **maps** subfolder, the same as any other map content. There's no special entity or key required to make a map "Workshop-ready".

If two enabled addons both provide a file at the same relative path, the Subscribed tab flags both with a conflict warning, as described in the Browsing, Subscribing, and Enabling Addons section, and whichever mounted most recently takes effect.
