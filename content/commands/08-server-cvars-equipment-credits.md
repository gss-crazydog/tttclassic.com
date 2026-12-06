# Server CVars: Equipment Credits

## Traitor Credits

*Traitors use equipment credits to purchase items from the traitor shop. Credits are earned through kills and round milestones.*

| CVar | Default | Description |
| --- | --- | --- |
| **ttt_credits_traitor_starting** | 2 | Equipment credits each traitor starts the round with. |
| **ttt_credits_traitor_detkill** | 1 | Credits awarded directly to a traitor the moment they kill a detective. This is a direct per-kill award, separate from the innocent-kill group award. |
| **ttt_credits_traitor_alonebonus** | 1 | Bonus credits given to a traitor at the start of the round if they are the only traitor selected for that round. |
| **ttt_credits_traitor_award_killed_percent** | 0.35 | When the fraction of dead innocents reaches this threshold, all living traitors receive **ttt_credits_traitor_kill** credits as a group award. For example, with 0.35 and 10 innocents, the award triggers once 4 of them have died. |
| **ttt_credits_traitor_kill** | 1 | Number of credits each living traitor receives when the innocent-kill percentage threshold is reached. This is a group award, not a per-kill award. |
| **ttt_credits_traitor_award_repeat** | 1 | When enabled, the group credit award can trigger multiple times per round. Once the threshold is reached and credits are awarded, the counter resets and the award fires again after another full threshold-worth of innocents are killed. When disabled, the award fires at most once per round. |

---

## Detective Credits

*Detectives use equipment credits to purchase items from the detective shop. They start each round with body armor and (by default) a DNA scanner in addition to their starting credits. See ttt_starting_equipment_detective in the Spawning & Equipment section.*

| CVar | Default | Description |
| --- | --- | --- |
| **ttt_credits_det_starting** | 1 | Equipment credits each detective starts the round with (in addition to the body armor they always receive, and whatever ttt_starting_equipment_detective grants). |
| **ttt_credits_det_traitor_kill** | 0 | Credits awarded to the detective who personally kills a traitor. Default 0 (no personal reward). |
| **ttt_credits_det_traitor_dead** | 1 | Credits awarded to all detectives when a detective kills a traitor. If there are two detectives and one kills a traitor, both receive this credit. This award only triggers when a detective lands the killing blow. |
