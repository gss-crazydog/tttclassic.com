# ttt_win

A point entity that allows the map to force a win for either the Traitors or the Innocents. This entity has two modes of operation based on how it is triggered. Will only fire if the round is active.

| Signal | Effect |
| --- | --- |
| Turn On / Toggle | Fire the **ttt_win** entity's targetname with this signal to trigger a Traitor win. |
| Turn Off | Fire the **ttt_win** entity's targetname with this signal to trigger an Innocent win. |

You can use entities like **trigger_relay** or **func_button** to send these specific signals.
