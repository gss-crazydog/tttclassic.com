# Requiring a Workshop Item on Your Server

This section is only relevant to **dedicated** servers. If you're hosting from within the game (Create Server, or just playing as a listen server host), this all happens automatically: whatever Workshop items you have subscribed and enabled in your own Workshop Manager are what your server has loaded, and connecting players are told to download the same content with no extra setup. See the Browsing, Subscribing, and Enabling Addons section to manage that.

A dedicated server has no local player and no Workshop Manager of its own to subscribe or enable items in, so instead you pin required items with a config file, and the server downloads and mounts them on its own.

## addons.txt

Edit **ttt_workshop/addons.txt** next to your dedicated server's **ttt** mod folder. The server creates it from **addons.default.txt** on its first start, and game updates never overwrite it. List one numeric Workshop item ID per line. Lines starting with **//** are comments, and blank lines are ignored:

```
// List of Steam Workshop item IDs this dedicated server should keep downloaded
// and mounted into ttt_addon/ (maps, models, or any other addon content).
// One numeric Workshop ID per line. "//" starts a comment. Blank lines are ignored.
//
// Example:
// 123456789
// 987654321
3769651841
```

You can find an item's numeric ID in its Workshop page URL.

On startup, the dedicated server logs into Steam, downloads every listed item, and mounts it into its own **ttt_addon** folder using the same subfolder and extension rules described in the Content Folder Structure section.

The server checks these items for updates on startup, every few minutes while it runs, and around each map change. A new version is downloaded while the current map goes on, and the server uses it from the next map on. Changes to **addons.txt** are picked up the same way: a new item is downloaded at the next check, and an item you removed is taken out at the next map change. Run **ttt_workshop_redownload** to download everything again.

## Automatic Map Downloads

Once a Workshop map is mounted, whether that's a dedicated server pulling it from **addons.txt** or a listen server host who simply has it subscribed and enabled, the server automatically tells each connecting client to download and mount it, along with every other mounted addon relevant to that map, before they finish joining. An addon counts as relevant if it isn't itself a map pack for a different map, so shared content like extra player models or sounds syncs automatically too. Players see a download progress box while this happens, with a button to cancel and go back to the menu, and don't need to have subscribed to anything beforehand.

Only the addons a dedicated server has locally via **addons.txt** can be offered this way, and only up to 64 addons sync per connect (the current map's own item always counts toward that limit first). If your server relies on more Workshop content than that for a single map, or content that isn't mounted server-side at all, players should subscribe to it separately from the Workshop so they have it enabled.
