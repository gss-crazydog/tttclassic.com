# The Modify Hub

Entities added through the Adding Entities section are new entities this system creates itself. The Modify hub, opened via **Modify Map Entities** on the main menu, is for the opposite case: changing or deleting an entity that's already baked into the compiled map (a func_door the mapper placed, a stock item, and so on), the same kind of edit the Modifying Existing Map Entities section describes doing by hand in the .vdf file, but staged interactively instead.

![The Modify Map Entities menu.](images/entity_menu/modify_hub.png)

While the Modify hub is open, the non-solid map entities within 512 units are shown in magenta, a box for a brush entity (a trigger, for example) and a beam for a point entity. The one being edited blinks white. The placed-entity markers of the Adding Entities section are hidden there.

- **Get Entity at Crosshair**: Traces along your crosshair and reports the compiled map entity it hits, if any (its classname plus whatever identifies it: targetname, compiled model, or origin). From the result, choose **Modify** (escalates straight to the Advanced Editor's Edit Entity tab, described in the Advanced Editor Panel section, since there's nothing meaningful to stage without keyvalues to type) or **Remove** (asks for confirmation, then stages the removal), or **Check Again** to re-trace.
- **Modify Non-Solid Entities**: A crosshair trace can't hit an entity with no solid model (trigger volumes, some point entities). This instead searches for the nearest such entity within 128 units of the player, the same way **Edit/Remove Nearby Entity** does for custom-placed entities. Offers the same Modify/Remove choice, plus **Find Next Nearest** to cycle to the next-closest match if the wrong one was found.
- **Modified Entities (N)**: Lists every modification and removal staged so far. Selecting one shows **Edit (Advanced)** (modifications only, since a removal has nothing left to edit) and **Discard**, to drop that staged change entirely.
- **Advanced Editor...**: Opens the same Advanced Editor panel as the main menu's item of the same name.
- **Edit Worldspawn**: Stages (or reopens, if one's already staged) a modify block against worldspawn itself, the map's own entity. It holds keyvalues like message/skyname/the round-event target fields (see the TTT Classic Mapping guide's worldspawn section for the full list). Worldspawn can't be found via **Get Entity at Crosshair** or **Modify Non-Solid Entities** (a trace hitting static level geometry isn't a meaningful "thing to point at," and there's only ever one worldspawn per map to find), so this is its only entry point. Escalates straight to the Advanced Editor's Edit Entity tab, same as **Get Entity at Crosshair**'s Modify option.

Staged modifications and removals aren't written to disk until saved: use either **Save Entities** on the main menu or the **Save Changes** button on the Advanced Editor's Select Map Entity tab.
