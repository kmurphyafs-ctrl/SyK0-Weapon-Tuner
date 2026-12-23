# SyK0's Weapon Tuner

Your Weapons. Your Rules.

An unofficial weapon tuning mod for Borderlands 2 (PC). Version 1.0.1.

## Installation

1. Install [Willow2 PythonSDK](https://github.com/bl-sdk/willow2-mod-manager/releases/latest).
2. Download `SyK0_Weapon_Tuner_v1.0.1.zip` from [Releases](https://github.com/kmurphyafs-ctrl/SyK0-Weapon-Tuner/releases/latest).
3. With the game closed, remove any previous Weapon Tuner folder or `.sdkmod` file from `Borderlands 2/sdk_mods`.
4. Extract the ZIP into `Borderlands 2/sdk_mods`.
5. Launch the game, enable the mod, choose your settings and press F7.

## Compatibility

- Single-player: Supported.
- Salvador / Gunzerking: Supported.
- Multiplayer as host: Supported.
- Multiplayer as client: Currently unsupported.

Other players' weapons remain unaffected during multiplayer hosting, as confirmed during testing.

## Features

Damage, fire rate, magazine capacity, projectile count, spread reduction, accuracy-kick reduction, reload speed, infinite ammo, elemental damage and elemental chance. Optional auto-apply when switching weapons, saved settings, HUD notifications, and four editable presets: Vanilla, Enhanced, Overpowered and Goodbye FPS.

## Controls

| Key | Action |
| --- | --- |
| F6 | Toggle tuning |
| F7 | Apply settings |
| F8 | Restore tracked weapon and disarm tuning |
| F9 | Cycle presets; F7 applies |
| F10 | Emergency restore of tracked properties |

## Warnings and compatibility

Back up your character saves. Restore weapon stats before saving and quitting. Emergency reset cannot recover missing items.

Extreme settings, particularly high projectile multipliers and explosive weapons, can cause severe FPS loss or crashes. The Goodbye FPS preset is intentionally extreme.

Gunzerking is supported as of v1.0.1, including independent weapon tracking and stat restoration. Special weapon interactions may still behave differently.

Multiplayer hosting has been successfully tested. Weapon tuning does not currently work when joining another player's session.

Please report bugs with your SDK version, weapon, character, settings and any console errors.

## Credits

SyK0: concept, project direction and in-game testing. ChatGPT (OpenAI): generated Python implementation and documentation. Thanks to the Willow2 PythonSDK contributors. No SDK binaries or game assets are distributed here.

The Python source is unchanged from the initial Nexus v1.0 release. See `syk0_bl2_mod/README.txt` for original release notes and additional limitations.
