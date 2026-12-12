# ttt_credit_adjust

A point entity that can be activated to give or take a specified number of equipment credits from a player. It fires different outputs depending on whether the transaction was successful. This works for any role with credits (Traitors and Detectives).

| Property | Default | Description |
| --- | --- | --- |
| **Credits** (credits) | 0 | The number of credits to attempt to subtract from the activating player. Set to negative to give credits. |

**Outputs**:

| Output | Description |
| --- | --- |
| **On Success** (OnSuccess) | Fired if the player has enough credits and they are successfully subtracted, or if credits were given. |
| **On Fail** (OnFail) | Fired if the player does not have enough credits. |
