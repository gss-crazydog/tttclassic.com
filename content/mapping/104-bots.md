# Bots

Bots walk on a navigation mesh that is generated from the compiled map (**maps/nav/<map>.nav**). It covers the floor players can walk on, with links for drops, jumps and ladders it finds by itself. Bots also understand teleporters (**trigger_teleport**), doors, and pushes (**trigger_push**) that a button switches on, at run time, so these need nothing from you.

Where the generator misses a way across, add a **ttt_bot_nav_link**. The usual cases are a beam or plank too thin for the mesh, a jump that is only possible with a running start, or a drop the generator ruled out.

For a map you cannot change, the same links can go in a text file next to its navmesh, **maps/nav/<map>.navlinks**, one per line: the kind (**walk**, **jump** or **drop**), the start x y z, the end x y z, and **twoway** for a link bots may take both ways. Lines starting with // are comments.

```
// The plank over the pit
walk 3330 0 0 3670 0 0 twoway
```
