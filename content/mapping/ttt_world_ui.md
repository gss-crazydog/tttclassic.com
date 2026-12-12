# ttt_world_ui, ttt_world_ui_point and ttt_world_ui_set

Your own panel in the world, made from a VGUI layout file like the game's own menus: a keypad, a vote board, a scoreboard for a minigame. Players aim at it with the crosshair, which becomes a pointing hand, and click. They can look and walk away at any time. Its buttons fire entities in your map.

**ttt_world_ui** is a brush entity. The panel is drawn on the brush's first face with the Screen Texture (**TTT_SCREEN** unless you name another one), as wide as that face, so make the face the same shape as your layout. **ttt_world_ui_point** is the same panel floating in the air.

### The layout

A .res file in **ui/maps/**, for example **ui/maps/mymap/keypad.res**. Players download it with the map. The first block is the panel itself and sets its size in pixels (at most 640 by 480). Each block after it is a control. Only Label, Button, ImagePanel, ProgressBar, Slider, CheckButton, Divider, Panel and EditablePanel may be used. A layout with anything else isn't shown, and the console says why.

An ImagePanel's **image** is a .tga named without its extension. Put it in **ui/maps/** too, for example **ui/maps/mymap/logo** for **ui/maps/mymap/logo.tga**, and players download it with the map. Up to 16 images per layout are downloaded.

The panel is drawn at the layout's pixel size and stretched over the face. Make the layout as big as the limit allows in the face's shape and give text large fonts, or it looks blurry up close.

```
"ui/maps/mymap/keypad.res"
{
	"Keypad"
	{
		"ControlName"		"EditablePanel"
		"fieldName"		"Keypad"
		"wide"			"320"
		"tall"			"200"
		"paintbackground"	"1"
		"bgcolor_override"	"20 24 40 235"
	}
	"Display"
	{
		"ControlName"		"Label"
		"fieldName"		"Display"
		"xpos"	"10"	"ypos"	"10"	"wide"	"300"	"tall"	"30"
		"labelText"		"Enter the code"
		"font"			"TTT_FontSize_Large"
	}
	"Open"
	{
		"ControlName"		"Button"
		"fieldName"		"Open"
		"xpos"	"10"	"ypos"	"60"	"wide"	"100"	"tall"	"36"
		"labelText"		"Open"
		"command"		"open"
	}
}
```

### Buttons

A button's **command** fires the targetname in the key **out_<command>** of the entity, with the player who pressed it as the activator. For the layout above, add the key **out_open** with the value **vault_door** (turn SmartEdit off in Hammer or J.A.C.K to add a key). A command is only taken from a player who can see the panel and is close to it, a few times a second at most. Commands may use letters, digits, **_** and **-**.

To split a panel into pages, give controls a **"page"** key (1, 2, ...) in the layout: they show only on that page, the others on every page. A button with the command **page_next** or **page_prev** turns the page for that player alone, instantly, and wraps around. Turning the page overrides a ttt_world_ui_set Visible on a control with a page key.

To outline a button while the crosshair is on it, add **hover_border** to the first block with a color and alpha, like **"255 220 40 255"**, and **hover_border_wide** for its thickness in pixels (default 2). A button with no background of its own then works as an invisible clickable area over something in the world.

### Changing the panel

**ttt_world_ui_set** changes a control of the **ttt_world_ui** named in its Target when it is triggered. With Who sees it set to Everyone, players who join later see the change too. With Only the activator, only the player who triggered it sees it.

**ttt_world_ui and ttt_world_ui_point**:

| Property | Default | Description |
| --- | --- | --- |
| **Layout** (layout) | - | A VGUI .res file in ui/maps/ (for example ui/maps/mymap/keypad.res). Players download it. Its first block sets the size in pixels, at most 640 by 480. |
| **Interaction** (interaction) | Crosshair | Crosshair lets players click it. None only shows it. |
| **Use distance** (cursor_distance) | 128 | How close a player has to be to the point of the panel they aim at to use it. They also have to be able to see that point, walls block it and glass does not. Dead players and spectators cannot use it. |
| **Draw distance** (drawdistance) | 0 | Not shown farther away than this, 0 for any distance. |
| **Draw over walls** (alwaysontop) | No | Yes shows it through walls. |
| **Roles** (roles) | - | Comma separated roles that see and use it, for example Traitor,Detective. Blank for everyone. The dead and spectators see it whatever the role. |
| **Screen Texture** (screen_texture) | TTT_SCREEN | ttt_world_ui only. The texture of the face it is drawn on. |
| **Width** (width) | 64 | ttt_world_ui_point only. Width in world units, the height follows the layout's shape. |
| **Orientation** (orientation) | Faces the player | ttt_world_ui_point only. Faces the player, Faces the player but stays upright, or Fixed (turned by Pitch Yaw Roll). |

**Spawnflags**:

| Value | Default | Description |
| --- | --- | --- |
| **1** (Start Hidden) | Off | Hidden until triggered. |
| **2** (Only the activator) | Off | Triggering it shows or hides it only for the player who triggered it. |
| **32** (Not solid) | Off | Players and bullets pass through the brush. The point version is never solid. |

Triggering it shows and hides it. A new round puts it back the way it started, with the layout's own text and values.

**ttt_world_ui_set**:

| Property | Default | Description |
| --- | --- | --- |
| **Target** (target) | - | The ttt_world_ui (or ttt_world_ui_point) to change. |
| **Control** (control) | - | The control's name (fieldName) in the layout. |
| **Property** (property) | Text | Text, Visible (0 or 1), Enabled (0 or 1), or Value (a progress bar from 0 to 1, a slider, a check box 0 or 1). |
| **Value** (value) | - | Up to 127 characters. A #TOKEN is shown in each player's language. |
| **Who sees it** (scope) | Everyone | Everyone, or Only the activator. |
