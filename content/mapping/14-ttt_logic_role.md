# ttt_logic_role

This entity is a conditional trigger that fires different outputs based on the role of the activating player. It can be used to create role-specific paths, buttons, or traps.

**Usage:**
Add a key with the name of the role you want to filter for (e.g., traitor, detective, jester) and set the value to 1. You can add multiple role keys to allow multiple roles to pass.

| Property | Default | Description |
| --- | --- | --- |
| **Players checked** (receive) | Activator only | Whether to check only the activator, or every living player. When checking all living players, each one is checked on their own and is the activator of the output that fires for them. Dead players and spectators are skipped. |

| Value | Description |
| --- | --- |
| 0 | Activator only (default) |
| 1 | All living players |

**Outputs**:

| Output | Description |
| --- | --- |
| **On Pass** (OnPass) | This target is fired if the activating player matches one of the specified roles. |
| **On Fail** (OnFail) | This target is fired if the activating player does not match any of the specified roles. |

---

## Equipment for One Role

With **Players checked** set to all living players, a map can give each role its own equipment when the round starts:

1. Set the worldspawn **Round Start Target** (RoundStart) to the **ttt_logic_role**.
2. Give the **ttt_logic_role** the role keys (e.g. traitor 1) and **Players checked** 1.
3. Point **On Pass** at a **game_player_equip** with the **Use Only** spawnflag and the items for that role. Point **On Fail** at another one for everyone else, if they get something too.

---

## Building a Traitor Tester

This can be used to build a basic traitor tester in this way:

1. Create and configure a **ttt_logic_role**.
2. Create a **multisource** - this will control if the tester is active.
3. Create a **trigger_multiple** - set the target to the **ttt_logic_role** and the master to the **multisource**.
4. Create a **trigger_relay** - set the target to the **multisource** and set the triggerstate to toggle.
5. Create a **multi_manager** - activate the **trigger_relay** twice. One at 0 and again at 0.1.
6. Create a **func_button** - set the target to the **multi_manager**.

How it works:

1. When the **func_button** is pressed, it will activate the **multi_manager**.
2. The **multi_manager** will activate the **trigger_relay**.
3. The **trigger_relay** will activate the **multisource**.
4. The **multisource** will activate the **trigger_multiple**.
5. When a player activates the **trigger_multiple**, it will activate the **ttt_logic_role**, which will activate one of the outputs.
6. 0.1s later, the **multi_manager** will activate the **trigger_relay** again.
7. The **trigger_relay** will activate the **multisource** again.
8. The **multisource** will deactivate the **trigger_multiple**.
