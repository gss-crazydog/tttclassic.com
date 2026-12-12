# Traitor & Role Logic

This category covers TTT's role-aware logic entities: buttons only Traitors can use, conditional triggers that branch on the activating player's role, walls only some roles run into (**func_role_clip**), and entities that adjust credits, attribute damage, or force a round outcome. Combine them with stock trigger/relay entities (**trigger_multiple**, **trigger_relay**, **multisource**, **multi_manager**) to build traps, shops, and puzzles that behave differently depending on who's using them.

A related entity, **player_weaponstrip**, strips weapons from the activating player with the same weapon-type filtering as **ttt_weapon_check** below. Since it's a modified stock classname, it's documented in the "Stock Half-Life Entities (Modified by TTT)" category later in this guide rather than here.
