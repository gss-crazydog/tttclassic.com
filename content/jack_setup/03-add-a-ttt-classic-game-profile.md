# Add a TTT Classic Game Profile

## Navigate to Tools -> Options

![Navigate to Tools -> Options](images/jack_setup/step-01.png)

## Click the "Game Profiles" tab

![Click the Game Profiles tab](images/jack_setup/step-02.png)

## Click "Edit" in the "Configuration" section

![Click Edit in the Configuration section](images/jack_setup/step-03.png)

## Click "Add"

![Click Add](images/jack_setup/step-04.png)

## Enter "TTT Classic"

![Enter TTT Classic](images/jack_setup/step-05.png)

## Click "Close"

![Click Close](images/jack_setup/step-06.png)

## Add the FGD files

> **Important Note**: Here and below, if you are using the Steam version of J.A.C.K., replace `C:/Program Files/J.A.C.K` with `C:/Program Files (x86)/Steam/steamapps/common/J.A.C.K`.

On the "Game" tab, click the "Add" button. Add the following FGDs:

- `C:/Program Files/J.A.C.K/halflife/zhlt.fgd`
- `C:/Program Files (x86)/steam/steamapps/common/TTT Classic/ttt/ttt.fgd`

![Add the FGD files](images/jack_setup/step-07.png)

## Update the default entities

This step is optional, but recommended.

- Set the "Default PointEntity class" to `info_player_deathmatch`.
- Set the "Default SolidEntity class" to `func_wall`.

![Update the default entities](images/jack_setup/step-08.png)

## Set up the Directories

On the "Directories" tab, set the following directories:

*Note: "Source Maps Directory" can be any folder you want.*

*Note: The "Model Viewer" is Half-Life Asset Manager, which can be downloaded from [GitHub](https://github.com/SamVanheer/HalfLifeAssetManager/releases/tag/HLAM-V3.0.0).*

| Directory Name | Path |
| --- | --- |
| **Game Executable** | `C:/Program Files (x86)/steam/steamapps/common/TTT Classic/ttt.exe` |
| **Base Game Directory** | `C:/Program Files (x86)/steam/steamapps/common/TTT Classic/valve` |
| **Mod Directory** | `C:/Program Files (x86)/steam/steamapps/common/TTT Classic/ttt` |
| **Source Maps Directory** | `C:/Users/YourUserName/bspsrc` |
| **Model Viewer** | `C:/Program Files (x86)/Half-Life Asset Manager/HLAM.exe` |

![Set up the Directories](images/jack_setup/step-09.png)

## Set up Textures

On the "Textures" tab, click "Add Files...". Add all of the default Half-Life WAD files and the TTT WAD files.

*Note: If you ever want to add more textures, come back to this screen and add the new WAD file.*

- `C:/Program Files (x86)/steam/steamapps/common/TTT Classic/valve/decals.wad`
- `C:/Program Files (x86)/steam/steamapps/common/TTT Classic/valve/halflife.wad`
- `C:/Program Files (x86)/steam/steamapps/common/TTT Classic/valve/liquids.wad`
- `C:/Program Files (x86)/steam/steamapps/common/TTT Classic/valve/xeno.wad`
- `C:/Program Files (x86)/steam/steamapps/common/TTT Classic/ttt/cs_747.wad`
- `C:/Program Files (x86)/steam/steamapps/common/TTT Classic/ttt/cs_bdog.wad`
- `C:/Program Files (x86)/steam/steamapps/common/TTT Classic/ttt/cstrike.wad`
- `C:/Program Files (x86)/steam/steamapps/common/TTT Classic/ttt/tswad.wad`
- `C:/Program Files (x86)/steam/steamapps/common/TTT Classic/ttt/ttt.wad`

![Set up Textures](images/jack_setup/step-10.png)

## Set up Build Programs

On the "Build Programs" tab, set the build programs as follows:

| Executable | Path |
| --- | --- |
| **CSG Executable** | `C:/Program Files/J.A.C.K/halflife/hlcsg.exe` |
| **BSP Executable** | `C:/Program Files/J.A.C.K/halflife/hlbsp.exe` |
| **VIS Executable** | `C:/Program Files/J.A.C.K/halflife/hlvis.exe` |
| **LIGHT Executable** | `C:/Program Files/J.A.C.K/halflife/hlrad.exe` |

![Set up Build Programs](images/jack_setup/step-11.png)

## Click OK
