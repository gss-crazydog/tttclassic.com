# Overview

The Entity Menu System is an in-game tool that lets the server host add, manage, and configure game entities on any map without needing to decompile or recompile the map itself. This allows for fine-tuning player spawns, item placement, and map-specific rules on the fly.

The system has two parts that work together:

- An in-game **quick menu** (opened with **ttt_ent_menu**) for placing new entities and doing simple edits without leaving the game.
- An **Advanced Editor** panel, reached from the quick menu, for detailed editing: keyvalues, spawnflags, and custom bounding boxes.

All changes are saved to a map-specific configuration file: **maps/<mapname>_ttt.vdf**. This file can also be created and edited by hand instead of using the menu. See the Entity File Format section onward for its layout.

*The in-game menu is only accessible to the host on a listen server. It is not available on dedicated servers or for regular clients. Hand-editing the .vdf file has no such restriction: it's loaded the same way on a dedicated server, so it's the only way to configure entities there.*
