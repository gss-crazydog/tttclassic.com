# Server CVars: Karma System

*Karma tracks a player's team-damage history. Players who frequently damage or kill teammates accumulate lower karma, which reduces the damage they deal to other players. This discourages griefing without outright banning players immediately.*

---

## Damage Reduction

*At the start of each round, a player's karma determines their damage factor. Players at or above 1000 karma deal full damage. Below 1000, damage is reduced:*

1. **Strict mode** (**ttt_karma_strict** 1): drops steeply at low karma. At karma 800 ≈ 78% damage, karma 600 ≈ 40%, karma 450 ≈ 10% minimum.
2. **Non-strict mode** (**ttt_karma_strict** 0): a gentler curve. At karma 800 ≈ 90%, karma 600 ≈ 60%, karma 450 ≈ 24%.

*The damage factor is always clamped to the range [0.1, 1.0]. It does not apply to damage players do to themselves (their own grenades, C4 or suicide bomb).*

---

## Penalties & Rewards

*Killing or damaging a teammate costs karma calculated from the victim's own karma. For a kill, the damage value used is **ttt_karma_kill_penalty** (a fixed number, not actual HP dealt). Tripmine and C4 blast damage, and damage from landing on a teammate, do not trigger karma penalties at all. The exception is a tripmine that a player shoots or sets off with a grenade or rocket: its blast counts as that player's damage and is penalized like any other.*

*Fire (from incendiary grenades or C4) is only partially exempt from karma, unlike tripmines/C4 blast damage. When fire ignites, it starts a timer (**ttt_karma_fire_catch_window**) during which any teammate found within the fire's blast footprint is marked "caught". Damage to them stays fully penalized, so throwing fire directly onto or near a teammate still costs karma. A teammate who only enters the fire after the window closes takes fully karma-free damage. For a caught teammate, the penalty then decays linearly to zero over the remainder of the fire's own lifetime (scaled by **ttt_karma_fire_decay_fraction**). A teammate who escapes quickly costs real karma, one who's trapped for the fire's full duration doesn't bleed the thrower's karma indefinitely. A friendly-fire kill via fire is never forgiven by more than **ttt_karma_fire_kill_min_penalty** if the victim was ever caught, even if decay had otherwise fully run its course.*

*If a player damages or kills a teammate who damaged *them* within the last **ttt_karma_revenge_window** seconds, their karma penalty for that event is reduced by **ttt_karma_revenge_reduction** (e.g. 0.5 = half penalty). This softens the karma hit for fighting back against an RDMer instead of just eating the damage.*

*Killing a traitor awards karma as a reward. Dealing damage to a traitor without killing them also rewards a smaller amount based on actual damage dealt.*

---

## CVars

| CVar | Default | Description |
| --- | --- | --- |
| **ttt_karma** | 1 | Enable the karma system. When disabled, all players deal full damage regardless of team-kill history. |
| **ttt_karma_strict** | 1 | Enable strict karma mode. Strict mode uses a steeper penalty curve, so players at lower karma values deal significantly less damage than in non-strict mode. |
| **ttt_karma_starting** | 1000 | Karma value all new players start with, and the reset value at each map start when **ttt_karma_persist** is off. |
| **ttt_karma_max** | 1000 | Maximum karma a player can accumulate. Players at or above this value deal full damage. |
| **ttt_karma_kill_penalty** | 15 | The damage value used when calculating karma loss for killing a teammate. With defaults (ratio = 0.001, victim at max karma 1000): penalty = 1000 × (15 × 0.001) = 15 karma lost per teamkill at full karma. Killing lower-karma victims costs proportionally less. |
| **ttt_karma_ratio** | 0.001 | Penalty multiplier used in the karma penalty formula for both kills and damage. Increasing this raises karma loss per event. The multiplier is clamped so a single event cannot cost more than the victim's full karma value. |
| **ttt_karma_round_increment** | 5 | Karma gained at the end of each round simply for participating and not suiciding. |
| **ttt_karma_clean_bonus** | 30 | Bonus karma awarded at the end of a round if the player caused no unjustified team damage that round. |
| **ttt_karma_clean_half** | 0.25 | Controls the exponential decay rate for end-of-round karma bonuses when a player's karma is above the starting value. Only relevant when **ttt_karma_max** is set higher than **ttt_karma_starting**. With both at 1000 (the defaults), this value has no effect. |
| **ttt_karma_traitorkill_bonus** | 40 | The bonus damage value used when calculating karma gain for killing a traitor. Higher values give a larger karma reward per traitor kill. |
| **ttt_karma_traitordmg_ratio** | 0.0003 | Reward multiplier per damage point dealt to a traitor. Used for both kill rewards and damage rewards. |
| **ttt_karma_persist** | 0 | Carry karma values over across map changes. When disabled, karma resets to **ttt_karma_starting** at the start of each map. |
| **ttt_karma_low_punishment** | 2 | What happens to a player whose karma falls to **ttt_karma_low_amount**, checked at the end and start of each round. 0 = nothing, 1 = kick with a short ban of **ttt_karma_low_kick_ban_minutes**, 2 = ban for **ttt_karma_low_ban_minutes**, 3 = spectate for **ttt_karma_low_spectate_minutes**. A kicked or banned player comes back with their karma reset. |
| **ttt_karma_low_amount** | 450 | Karma threshold at or below which a player gets the low karma punishment. |
| **ttt_karma_low_ban_minutes** | 60 | Length of the low karma ban in minutes. 0 = permanent ban. |
| **ttt_karma_low_kick_ban_minutes** | 2 | How many minutes a player kicked for low karma (**ttt_karma_low_punishment** 1, or a kick by vote) is banned, so they cannot rejoin during the preparing phase and play the next round. 0 = a plain kick. |
| **ttt_karma_low_spectate_minutes** | 30 | How many minutes a player with low karma must spectate (**ttt_karma_low_punishment** 3). Their own Spectator-only setting is not changed, so once the time is up their karma is reset and they join the game again on their own. The time is kept by Steam ID and keeps running across map changes and while the player is away. A server restart ends it. Admins can end it early with **ttt_karma_unlock**. |
| **ttt_karma_low_vote** | 0 | Instead of **ttt_karma_low_punishment**, the other players vote to forgive, spectate, kick or ban a player whose karma falls to **ttt_karma_low_amount**. A tie goes to the milder choice. With no votes, or no one to vote, **ttt_karma_low_punishment** applies. A ban by vote lasts **ttt_karma_low_ban_minutes** but is never permanent. Forgiving resets the player's karma. **ttt_karma_low_punishment** 0 turns the vote off too. |
| **ttt_karma_low_autokick** | 1 | **Deprecated**, use **ttt_karma_low_punishment**. Setting it or **ttt_karma_low_ban** sets **ttt_karma_low_punishment**: autokick 0 gives 0, autokick 1 with ban 0 gives 1, both 1 give 2. |
| **ttt_karma_low_ban** | 1 | **Deprecated**, use **ttt_karma_low_punishment**. See **ttt_karma_low_autokick**. |
| **ttt_karma_revenge_enabled** | 1 | Reduce the karma penalty for damaging/killing a teammate who recently attacked you first. |
| **ttt_karma_revenge_window** | 5 | How many seconds after being attacked by a teammate that hitting back still counts as "revenge" for **ttt_karma_revenge_enabled**. |
| **ttt_karma_revenge_reduction** | 0.5 | Fraction by which the karma penalty is reduced for a qualifying revenge hit (**0.5** = half penalty, **1** = no penalty). |
| **ttt_karma_fire_catch_window** | 2.5 | Seconds after a firenade/C4 fire ignites during which a teammate found in its blast footprint is marked "caught" (fully karma-penalized). Teammates who enter after this window has closed take no karma-penalized fire damage. |
| **ttt_karma_fire_decay_fraction** | 1.0 | Fraction of a fire's remaining lifetime (from the moment a teammate is caught) over which their karma penalty decays to zero. **1.0** = decays across the fire's full remaining life. Lower values decay faster (more forgiving), higher values decay slower. |
| **ttt_karma_fire_kill_min_penalty** | 0.5 | Minimum fraction of the normal kill penalty that always applies to a friendly-fire kill via fire, once the victim was ever caught. Prevents fire kills from becoming fully karma-free just because decay ran its course. |
| **ttt_karma_debugspam** | 0 | Print verbose karma calculation details to the server console for every karma event. |
