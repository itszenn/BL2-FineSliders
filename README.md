# FineSliders for Borderlands 2

[Download FineSliders.zip](https://github.com/itszenn/BL2-FineSliders/releases/latest/download/FineSliders.zip) · [한국어 설명](README.ko.md)

FineSliders changes two sliders in the existing Borderlands 2 options menu on PC.

| Setting | Range | Step |
| --- | --- | --- |
| Field of view | 70–120 | 1° |
| Mouse sensitivity | 1.0–100.0 | 0.1 |

## Install or update on Willow2 Mod Manager 3.8

1. Close Borderlands 2. If you need the SDK, follow the [official installation guide](https://bl-sdk.github.io/willow2-mod-db/). Leave legacy compatibility enabled.
2. Download **[FineSliders.zip](https://github.com/itszenn/BL2-FineSliders/releases/latest/download/FineSliders.zip)** from the release assets.
3. Open the Borderlands 2 game folder. Extract the ZIP into `sdk_mods` next to `Binaries`. Check the final path below. If updating, replace `__init__.py` and keep `sensitivity.txt`.
4. Start the game and open **Mods → FineSliders**. Look for **By itszenn** and **Enabled**. You can toggle the mod here. Reopen Options after changing it.

```text
Borderlands 2/
├── Binaries/
└── sdk_mods/
    └── FineSliders/
        └── __init__.py
```

**Upgrading from v1.0.0?** If the Mods menu disappeared, replace the old script before starting the game again. Keep only one copy of FineSliders. If your old copy is still in `Binaries/Win32/Mods`, move its folder to `sdk_mods` before extracting the update.

**Still using PythonSDK 0.7.10?** Extract to `Binaries/Win32/Mods` instead. Use only the path for your SDK.

## Setting your sensitivity

The menu sends whole numbers, so **divide the displayed mouse value by 10**. For example, set the slider to **15** for a sensitivity of **1.5**. Use the left and right arrow keys for single steps. FOV displays in degrees without scaling.

The game profile stores the whole part of your sensitivity. FineSliders saves the precise setting in `FineSliders/sensitivity.txt`. Everyone using the same installation shares this file. If the setting resets after restarting, check `Binaries/Win32/Plugins/unrealsdk.log` on Willow2 or `Binaries/Win32/python-sdk.log` on the old SDK for a FineSliders write error.

## Uninstall

Return both sliders to values within the original game ranges, close the game, then move the FineSliders folder out of the SDK mod directory.

## Credits

[itszenn](https://github.com/itszenn) designed and playtested FineSliders. [OpenAI Codex](https://github.com/codex) helped implement the sliders and write the tests.

## Development

Run `python -B test_sliders.py` with Python 3.10 or later to check menu registration, toggling, CP949 compatibility, slider limits, scaling, and persistence using a mock SDK. To check in-game, set FOV to 120 and mouse sensitivity to 15, restart the game, and verify both sliders retain their values.
