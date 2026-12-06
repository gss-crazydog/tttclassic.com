# ttt_ignite

A point entity that sets its activator on fire, the way the flare gun does. A corpse burns away, a breakable wooden **func_pushable** or **func_breakable** burns until it breaks, and a player burns for a few seconds.

Fire it from a **trigger_multiple** or **trigger_once** with the Pushables or Corpses spawnflag to burn what is dropped into it. Name it as a **ttt_damageowner**'s Damager to credit the fire to that player (see the ttt_damageowner section earlier in this guide). Without one, nobody is credited.

**Spawnflags**:

| Value | Default | Description |
| --- | --- | --- |
| 1 | Off | Burn Target Only. The fire burns only what it is on: it does not hurt anyone near it or set nearby objects alight. Use it for a body incinerator, where the burning body would otherwise hurt whoever drops it in. |
