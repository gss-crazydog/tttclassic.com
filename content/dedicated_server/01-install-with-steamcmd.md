# Install the Server with SteamCMD

The first step is to download the TTT Classic Dedicated Server with SteamCMD. You can learn more about how to use SteamCMD on the [Valve Developer Wiki](https://developer.valvesoftware.com/wiki/SteamCMD).

1. [Download and install SteamCMD](https://developer.valvesoftware.com/wiki/SteamCMD).
2. Run SteamCMD, and run the following commands:

```
// <path> should be the path (relative or absolute) to where you want to install the server
force_install_dir <path>
login anonymous
app_update 4753110 validate
quit
```
