# SyK0's Weapon Tuner

Your Weapons. Your Rules.

An unofficial offline single-player weapon tuning mod for Borderlands 2 (PC). Version 1.0.0.

## Installation

1. Install [Willow2 PythonSDK](https://github.com/bl-sdk/willow2-mod-manager/releases/latest).
2. Download `syk0_bl2_mod.sdkmod` from [Releases](https://github.com/kmurphyafs-ctrl/SyK0-Weapon-Tuner/releases/latest).
3. With the game closed, place the file directly in `Borderlands 2/sdk_mods`. Do not extract it. If upgrading from the folder-based Nexus version, remove or move the old `syk0_bl2_mod` folder outside `sdk_mods` first, keeping a backup. Do not install both versions together.
4. Launch the game and enable **SyK0's BL2 Mod** in Mods. Choose your settings and press F7.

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

Back up your character saves. Restore before saving and quitting. Emergency reset cannot recover missing items. Extreme settings, particularly on explosive guns, can cause severe FPS loss or crashes. Camera recoil may remain; special weapons and dual wield may behave differently. Multiplayer is not supported. Broader compatibility testing remains pending. Report bugs with your SDK version, weapon, character, settings and console errors.

## Credits

SyK0: concept, project direction and in-game testing. ChatGPT (OpenAI): generated Python implementation and documentation. Thanks to the Willow2 PythonSDK contributors. No SDK binaries or game assets are distributed here.

The Python source is unchanged from the initial Nexus v1.0 release. See `syk0_bl2_mod/README.txt` for original release notes and additional limitations.
