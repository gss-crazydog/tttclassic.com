# The Main Menu

The main menu provides the primary options for managing entities.

![The Entity Editor menu.](images/entity_menu/quick_menu.png)

- **Add Entity**: Opens a sub-menu for creating new entities and placing them in the world (see the Adding Entities section).
- **Edit/Remove Nearby Entity**: Jumps straight to the detail page (Move To Me, Duplicate, Delete, etc.) for whichever custom-placed entity is closest to the player, within a 128-unit radius.
- **List All Placed Entities**: Lists every custom entity placed so far, paginated if there are more than fit on one page. Selecting one opens the same detail page as above.
- **Recently Used**: Re-opens the category of the last few entity types placed, so placing several of the same thing in a row doesn't mean re-navigating the Add Entity submenu each time.
- **Map Settings**: Configure rules for how custom entities interact with the map's default entities (see the Map Settings section).
- **Advanced Editor...**: Opens the Advanced Editor panel (see the Advanced Editor Panel section) for detailed editing of the entities placed through this menu.
- **Modify Map Entities**: Opens the Modify hub (see the Modify Hub section) for changing or removing entities that are already part of the compiled map, rather than ones placed by this system.
- **Remove All Entities**: Removes all custom entities from the map. This action must be saved to be made permanent.
- **Save Entities**: Saves all current entity placements, staged modifications/removals, and map settings to the **maps/<mapname>_ttt.vdf** file.
