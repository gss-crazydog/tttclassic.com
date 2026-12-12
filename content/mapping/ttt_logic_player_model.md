# ttt_logic_player_model

A conditional trigger that fires different outputs depending on whether a player is currently wearing a specific player model. It is a filter like **ttt_logic_role** and works with any target, for example a **ttt_playermodel** that should only run for players wearing a certain model.

| Property | Default | Description |
| --- | --- | --- |
| **Model** (model) | - | The player model to check for. This model MUST be in the models/player folder (e.g. models/player/mymodel/mymodel.mdl). |
| **Players checked** (receive) | Activator only | Whether to check only the activating player or every player. See values below. |

**Checking for more than one model**

Like **multi_manager**, this entity accepts any number of extra Model keyvalues. Add another **model** key with a models/player path as its value. A player passes if they are wearing any of the models set.

**Players checked** (receive) values:

| Value | Description |
| --- | --- |
| **Activator only** (default) | Checks the player that activated this entity. |
| **All players** | Checks every player when this entity is triggered. Each player is checked on their own and is the activator of the output that fires for them, so a target set to affect only the activator (such as a **ttt_playermodel** with Players affected set to Activator only) changes exactly the players who passed. |

**Outputs**:

| Output | Description |
| --- | --- |
| **On Pass** (OnPass) | This target is fired if the player is wearing the model. |
| **On Fail** (OnFail) | This target is fired if the player is not wearing the model, or if Model is not a valid player model path. |
