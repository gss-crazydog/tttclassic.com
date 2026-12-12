# The Advanced Editor Panel

The Advanced Editor is a full dialog (opened via either menu's **Advanced Editor...** item) for editing beyond what the numbered quick-menu pages can offer: free-text keyvalues, per-classname spawnflags, and custom bounding boxes. It has three tabs.

## Select Entity

![Select Entity, with a placed ttt_random_weapon selected.](images/entity_menu/select_entity.png)

Lists the custom entities placed via the Adding Entities section (the same list "List All Placed Entities" shows), with columns for its number, classname, and targetname. Targetname is read from its own keyvalues and is blank if it doesn't have one. A **Create New Entity** section lets you type or pick a classname (the field autocompletes against every classname ttt.fgd knows about, plus ttt_clip) and click **Create** to add it at the player's position. ttt_clip is deliberately left out of the FGD itself (see the Creating New Map Entities section), since it's meant for this menu, not a map editor. Selecting an existing row fills in the **Selected Entity** section (classname, origin, and angles) and enables **Delete**, **Duplicate**, **Move To Me**, **Teleport To** (replaces the old ttt_ent_tp command), and **Save Changes**.

Any nearby placed entity with a custom bounding box set (see **Bounding Box** below) also draws as a wireframe box in-world automatically, up to the 5 closest at a time. No separate toggle is needed.

## Select Map Entity

![Select Map Entity lists the compiled entities of the map.](images/entity_menu/select_map_entity.png)

Lists every modification and removal staged from the Modify Hub first, with columns for its number, classname, targetname, model, origin, and whether it's a Modify or a Remove, followed by every *other* compiled entity in the map (point or brush, solid or not) with nothing staged against it yet, shown with "-" in the Action column - so an entity can be picked straight from this list instead of needing to find it with **Get Entity at Crosshair**/**Modify Non-Solid Entities** first. The targetname column shows the vdf-authored match value if the change was staged with one, otherwise whatever targetname the matched entity actually has baked into the compiled map, if any; for an unstaged entity it's just whatever targetname it has. The model and origin columns show that same change's own match criteria (see the Modifying Existing Map Entities section) when it was staged with one; an origin from a "near" match is prefixed "~" to mark it as a nearest-position match rather than an exact one. Worldspawn itself is left out of the unstaged portion of the list, since it isn't a discrete, pointable entity - use **Edit Worldspawn** for it instead, as described below.

Selecting a modification (or an unstaged entity, which quietly readies an empty one behind the scenes) enables **Move to Me** and **Teleport To** (if a position is known), and unlocks the Edit Entity tab below for that row; selecting a removal only enables **Teleport To**, since a removal has no fields to edit and nothing to move (it's going away). Merely selecting/looking at an unstaged entity doesn't turn it into a real modification, though - it keeps showing "-" in the Action column until something's actually changed about it (**Move to Me**, or a keyvalue/spawnflag on the Edit Entity tab), at which point it moves up into the modification list proper. **Reset** and **Remove** are mutually exclusive: **Reset** only enables for a real change (a modification with an actual keyvalue/spawnflag override, or any removal), dropping it entirely; **Remove** only enables for a still-unstaged entity (or one just selected but not yet actually edited), turning "modify this" into "delete this" instead - the same effect as staging a removal via **Get Entity at Crosshair**, but without needing to point at it first. An empty, still-unedited modification (a just-selected unstaged entity, or **Edit Worldspawn**/a crosshair-staged Modify before anything's been typed) is also left out of what actually gets written if left that way when saving. **Edit Worldspawn** stages (or reopens) the worldspawn modifier described in the Modify Hub section, regardless of what's selected. **Save Changes** here writes everything (staged changes and placed entities alike) to the .vdf file, the same as **Save Entities** on the main menu.

A compiled map entity whose classname TTT Classic's server doesn't have (for example one from a map made for another mod) never spawns, so nothing staged against it could take effect. Such a row shows **Unsupported** in the Action column instead of "-", can't be selected for editing, and is skipped by **Modify Non-Solid Entities**.

## Edit Entity

![Edit Entity for a func_door of the map.](images/entity_menu/edit_entity_tab.png)

The shared detail editor for whichever row is selected on either tab above (double-clicking a row jumps here directly). The selected entity or modification's name is shown at the top. From here you can edit:

- **Spawnflags**: Checkboxes for every spawnflag ttt.fgd declares for the entity's classname. Only the flags that classname actually supports are shown. A classname ttt.fgd has no entry for at all shows all 32 bits as raw "Spawnflag N" boxes instead.
- **Keyvalues**: A list of key/value rows. The key field autocompletes against every keyvalue ttt.fgd declares for the classname, but any key can still be typed by hand. For a modification, targetname, origin and (for a point entity) model are ordinary rows pre-filled with the compiled map's value, so they can be overridden like any other keyvalue. A brush entity's model (*12) is left out, it is the entity's geometry. **Add Keyvalue** appends a blank row; the **X** button on a row deletes it.
- **Bounding Box**: For brush-style entities, check **Use Custom Bounding Box** to set explicit Mins/Maxs offsets (see the Creating New Map Entities section for what these mean).

**Save Changes** here commits everything on the tab (spawnflags, keyvalues, and bounding box), the same as the other two tabs' Save Changes buttons.
