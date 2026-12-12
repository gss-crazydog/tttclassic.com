# Update steam_appid.txt

## These steps are very important, otherwise players will not be able to find or connect to your server

1. In your dedicated server files, next to the **`ttt`** folder, find or create a text file called **`steam_appid.txt`**. Inside that file, put **`4570530`** (without quotes) and nothing else.
2. Make **`steam_appid.txt`** read-only:
   On Windows: Right-click -> Properties -> check **Read-only** -> OK.
   On Linux: `chmod a-w steam_appid.txt`

To verify, your server file structure should look like (along with other files and folders):

```
Half-Life/
  valve/
  ttt/
  steam_appid.txt
```
