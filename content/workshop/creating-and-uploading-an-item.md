# Creating and Uploading an Item

![The Create tab, filled in for a new map.](images/workshop/create.png)

The **Create** tab is used both to publish a brand-new item and to update one you already own, via **Modify Addon** on the Uploaded tab (see the Managing Your Uploaded Items section).

## Fields

| Field | Notes |
| --- | --- |
| **Title** | Required. |
| **Description** | Shown on the item's Workshop page. Optional, but strongly recommended. |
| **Preview Image** | Required for a brand-new item. A .png or .jpg file no larger than 1 MB. 640x360 is an ideal size. When updating an already-published item, the existing preview will be used. |
| **Tags** | Check as many as apply: Background, Detective, Entity File, Equipment, Item, Map, Player Model, Player Skin, Sound, Spray, Traitor, UI, Weapon. Detective and Traitor mark what those roles can buy. |
| **Visibility** | Public, Friends Only, Hidden, or Unlisted. Defaults to Hidden so you can review before making an item public. |
| **Content Folder** | Required. The folder containing the files to publish. See the Content Folder Structure section for what's allowed inside it. |
| **Changelog** | Only shown once an item already exists, so on updates rather than on the very first upload. Describe what changed in this version. |

## Publishing

Click **Upload Item** (this becomes **Update Item** once the item exists) to publish. The dialog rejects the submission and shows an error if:

- The title is empty.
- The content folder doesn't exist.
- No preview image is set on a brand-new item.
- The content folder contains a disallowed file type, such as .exe, .dll, .bat, .cmd, .scr, .com, .msi, .sys, .drv, .lnk, or .url.

Once submitted, a progress bar walks through preparing your config, preparing and uploading your content, uploading the preview image, and committing the change on Steam's end. If you're subscribed to your own item, it can be mounted into your game as soon as the upload finishes, no restart required.

## Starting a New Addon

![Modify Addon fills in the form, and adds the Changelog field and the New Addon button.](images/workshop/update.png)

While editing an item, or right after publishing one, a **New Addon** button appears. Clicking it, after a confirmation, clears the form completely so your next upload creates a separate, brand-new Workshop item instead of updating the one you were just working on.
