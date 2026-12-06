# ttt_blood

A point entity that overrides the wall/floor blood decal texture and/or the in-air blood spray/drip particle color players leave behind when hit. If no ttt_blood entity is placed, players leave the engine's default red blood.

| Property | Default | Description |
| --- | --- | --- |
| **Spray Color** (spray_color) | - | Palette index (0-255) for the in-air blood spray/drip particle color. See the palette reference table below. Optional. If unset, uses the engine default red (247). |
| **Decal Texture 1** (decal1) | - | Name of a custom masked texture (e.g. "{myblood1") to use for the wall/floor blood decal instead of the built-in red one. Must be a texture present in decals.wad. An arbitrary texture from some other WAD, even one compiled into this map, will not resolve. Optional. If none of the Decal Texture fields are set, the built-in red decal is used. |
| **Decal Texture 2** / **3** / **4** (decal2 / decal3 / decal4) | - | Optional additional variants. If more than one Decal Texture is set, decals randomly alternate between all of them, the same way the built-in blood decals do. |

Only one ttt_blood entity is used per map; if more than one is placed, the first one found wins.

This only affects players. Monster blood is unaffected.

### Spray Color Palette

Spray Color is a raw index into the engine's fixed 256-color palette, the same one used for the classic Half-Life particle effects. It is not an RGB value. Each entry below is written as index: hex color, so a value of 247 (the default) renders as the dark red #670000.

| Index / Hex | Index / Hex | Index / Hex | Index / Hex | Index / Hex | Index / Hex | Index / Hex | Index / Hex |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 0: #000000 | 1: #0F0F0F | 2: #1F1F1F | 3: #2F2F2F | 4: #3F3F3F | 5: #4B4B4B | 6: #5B5B5B | 7: #6B6B6B |
| 8: #7B7B7B | 9: #8B8B8B | 10: #9B9B9B | 11: #ABABAB | 12: #BBBBBB | 13: #CBCBCB | 14: #DBDBDB | 15: #EBEBEB |
| 16: #0F0B07 | 17: #170F0B | 18: #1F170B | 19: #271B0F | 20: #2F2313 | 21: #372B17 | 22: #3F2F17 | 23: #4B371B |
| 24: #533B1B | 25: #5B431F | 26: #634B1F | 27: #6B531F | 28: #73571F | 29: #7B5F23 | 30: #836723 | 31: #8F6F23 |
| 32: #0B0B0F | 33: #13131B | 34: #1B1B27 | 35: #272733 | 36: #2F2F3F | 37: #37374B | 38: #3F3F57 | 39: #474767 |
| 40: #4F4F73 | 41: #5B5B7F | 42: #63638B | 43: #6B6B97 | 44: #7373A3 | 45: #7B7BAF | 46: #8383BB | 47: #8B8BCB |
| 48: #000000 | 49: #070700 | 50: #0B0B00 | 51: #131300 | 52: #1B1B00 | 53: #232300 | 54: #2B2B07 | 55: #2F2F07 |
| 56: #373707 | 57: #3F3F07 | 58: #474707 | 59: #4B4B0B | 60: #53530B | 61: #5B5B0B | 62: #63630B | 63: #6B6B0F |
| 64: #070000 | 65: #0F0000 | 66: #170000 | 67: #1F0000 | 68: #270000 | 69: #2F0000 | 70: #370000 | 71: #3F0000 |
| 72: #470000 | 73: #4F0000 | 74: #570000 | 75: #5F0000 | 76: #670000 | 77: #6F0000 | 78: #770000 | 79: #7F0000 |
| 80: #131300 | 81: #1B1B00 | 82: #232300 | 83: #2F2B00 | 84: #372F00 | 85: #433700 | 86: #4B3B07 | 87: #574307 |
| 88: #5F4707 | 89: #6B4B0B | 90: #77530F | 91: #835713 | 92: #8B5B13 | 93: #975F1B | 94: #A3631F | 95: #AF6723 |
| 96: #231307 | 97: #2F170B | 98: #3B1F0F | 99: #4B2313 | 100: #572B17 | 101: #632F1F | 102: #733723 | 103: #7F3B2B |
| 104: #8F4333 | 105: #9F4F33 | 106: #AF632F | 107: #BF772F | 108: #CF8F2B | 109: #DFAB27 | 110: #EFCB1F | 111: #FFF31B |
| 112: #0B0700 | 113: #1B1300 | 114: #2B230F | 115: #372B13 | 116: #47331B | 117: #533723 | 118: #633F2B | 119: #6F4733 |
| 120: #7F533F | 121: #8B5F47 | 122: #9B6B53 | 123: #A77B5F | 124: #B7876B | 125: #C3937B | 126: #D3A38B | 127: #E3B397 |
| 128: #AB8BA3 | 129: #9F7F97 | 130: #937387 | 131: #8B677B | 132: #7F5B6F | 133: #775363 | 134: #6B4B57 | 135: #5F3F4B |
| 136: #573743 | 137: #4B2F37 | 138: #43272F | 139: #371F23 | 140: #2B171B | 141: #231313 | 142: #170B0B | 143: #0F0707 |
| 144: #BB739F | 145: #AF6B8F | 146: #A35F83 | 147: #975777 | 148: #8B4F6B | 149: #7F4B5F | 150: #734353 | 151: #6B3B4B |
| 152: #5F333F | 153: #532B37 | 154: #47232B | 155: #3B1F23 | 156: #2F171B | 157: #231313 | 158: #170B0B | 159: #0F0707 |
| 160: #DBC3BB | 161: #CBB3A7 | 162: #BFA39B | 163: #AF978B | 164: #A3877B | 165: #977B6F | 166: #876F5F | 167: #7B6353 |
| 168: #6B5747 | 169: #5F4B3B | 170: #533F33 | 171: #433327 | 172: #372B1F | 173: #271F17 | 174: #1B130F | 175: #0F0B07 |
| 176: #6F837B | 177: #677B6F | 178: #5F7367 | 179: #576B5F | 180: #4F6357 | 181: #475B4F | 182: #3F5347 | 183: #374B3F |
| 184: #2F4337 | 185: #2B3B2F | 186: #233327 | 187: #1F2B1F | 188: #172317 | 189: #0F1B13 | 190: #0B130B | 191: #070B07 |
| 192: #FFF31B | 193: #EFDF17 | 194: #DBCB13 | 195: #CBB70F | 196: #BBA70F | 197: #AB970B | 198: #9B8307 | 199: #8B7307 |
| 200: #7B6307 | 201: #6B5300 | 202: #5B4700 | 203: #4B3700 | 204: #3B2B00 | 205: #2B1F00 | 206: #1B0F00 | 207: #0B0700 |
| 208: #0000FF | 209: #0B0BEF | 210: #1313DF | 211: #1B1BCF | 212: #2323BF | 213: #2B2BAF | 214: #2F2F9F | 215: #2F2F8F |
| 216: #2F2F7F | 217: #2F2F6F | 218: #2F2F5F | 219: #2B2B4F | 220: #23233F | 221: #1B1B2F | 222: #13131F | 223: #0B0B0F |
| 224: #2B0000 | 225: #3B0000 | 226: #4B0700 | 227: #5F0700 | 228: #6F0F00 | 229: #7F1707 | 230: #931F07 | 231: #A3270B |
| 232: #B7330F | 233: #C34B1B | 234: #CF632B | 235: #DB7F3B | 236: #E3974F | 237: #E7AB5F | 238: #EFBF77 | 239: #F7D38B |
| 240: #A77B3B | 241: #B79B37 | 242: #C7C337 | 243: #E7E357 | 244: #00FF00 | 245: #ABE7FF | 246: #D7FFFF | 247: #670000 |
| 248: #8B0000 | 249: #B30000 | 250: #D70000 | 251: #FF0000 | 252: #FFF393 | 253: #FFF7C7 | 254: #FFFFFF | 255: #9F5B53 |
