# point_hurt

A point entity that hurts its activator, like a **trigger_hurt** that only hurts whoever fired it. Fire it from a **trigger_multiple**'s On Start Touch to hurt each player who comes in, where a **trigger_hurt** would hurt everyone inside again and again. Name it as a **ttt_damageowner**'s Damager to credit the damage to that player (see the ttt_damageowner section earlier in this guide).

| Property | Default | Description |
| --- | --- | --- |
| **Damage** (dmg) | 10 | How much damage each trigger does. |
| **Damage Type** (damagetype) | Generic | The kind of damage, as for trigger_hurt: Generic, Crush, Bullet, Slash, Burn, Freeze, Fall, Blast, Shock, Drown, Nerve gas, Poison, Radiation or Acid. |
