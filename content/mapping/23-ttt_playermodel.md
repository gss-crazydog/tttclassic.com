# ttt_playermodel

Configures player models. When triggered, it can either force a specific model or reset to a random default model. A look it sets always wins over the skin or model a player picked for themselves in their settings. After a reset to random, those picks apply again.

| Property | Default | Description |
| --- | --- | --- |
| **Model** (model) | - | The player model to force. This model MUST be in the models/player folder (e.g. models/player/mymodel/mymodel.mdl). |
| **Skin** (playerskin) | - | Optional. The name of a skin of the model, the folder name in models/player/<model>/skins/. Leave empty for no skin. If the model does not have the skin, no skin is used. |
| **Custom Color** (playercolor) | - | Optional. Any color (red green blue) for the color mapped parts of the model (the top color of the model when a bottom color is set too). Leave empty to keep the color the player has anyway. |
| **Custom Bottom Color** (playerbottomcolor) | - | Optional. The color of the bottom color range of the model. Leave empty to use the same color as the top. Only models and skins that paint the bottom range show it, the stock models do not. |
| **Color the skin** (colorskin) | Color the skin | Only applies when Skin is set to a skin the model has. See values below. |
| **Action** (action) | Set | The action to perform when the entity is triggered. See values below. |
| **Players affected** (receive) | All players | Who this applies to. See values below. |

**Color the skin** (colorskin) values:

| Value | Description |
| --- | --- |
| **Color the skin** (default) | The color mapped parts of the skin are painted with the color. |
| **Use skin as painted** | The skin is drawn exactly as its textures are, with no color on it. Custom Color is ignored. Without a skin this does nothing and the model is colored as usual. |

**Action** (action) values:

| Value | Description |
| --- | --- |
| **Set** (default) | Applies the specified model and colors. |
| **Reset to random** | Picks a new random default model and color. When targeting the Activator, it resets their model match the default for the current round. |

**Players affected** (receive) values:

| Value | Description |
| --- | --- |
| **All Players** (default) | Applies server-wide, to every current and future player. |
| **Activator only** | Applies only to the activating player. |
