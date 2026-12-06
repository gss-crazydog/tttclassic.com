# Importing a Player Model

**Import model...** in the Player Models and Skins dialog turns a Counter-Strike 1.6 or Half-Life player model into a TTT one. Pick the **.mdl** with **Browse...** (it browses the **TTTClassic** folder) or type the full path of a model anywhere on the computer into **Model file**. A **<name>T.mdl** texture file next to it is read too. The model is saved to **ttt_addon/models/player/<folder>/** with an **info.txt** of the title and author, and the dialog offers it for every slot right away.

![Import a Player Model.](images/player_models/import_model.png)

**Color the clothing with the player color**, on by default, makes the model's clothing take the player color like the built-in models. It finds the clothing of the upper and the lower body by its color and colors whole pieces of cloth, so it is rough: straps or patches on the clothing can take the color too, and skin, faces, hands and black gear stay as painted. A model that already uses player colors ("Remap" or "DM_Base" textures, most Half-Life models) is left as its author made it. Turn it off to keep the model's own colors.

## What It Can Not Do

- Only models with a Biped skeleton can be imported, like the Counter-Strike and Half-Life player models and most models made from them. A model without the bones a weapon attaches to is refused.
- The mouth does not move on a model without the jaw bone of the Counter-Strike models.

When an import fails, the dialog says so and the console has the reason.
