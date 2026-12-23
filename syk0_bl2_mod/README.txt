SyK0's Weapon Tuner — 1.0.1
Author: SyK0 | Borderlands 2 PC | Single-player / multiplayer host

INSTALL
Restore your current weapon with F8 before quitting BL2. Keep a save backup
and the previous mod ZIP. With BL2 closed, back up and remove the old syk0_bl2_mod folder and any duplicate
syk0_bl2_mod.sdkmod, then extract the new folder into Borderlands 2/sdk_mods. Requires Willow2 PythonSDK Mod Manager
(the SDK used in development was v3.8 Slammer, Mods Base 1.12, UI Utils 1.5).
Enable SyK0's BL2 Mod in Mods. The in-game name and old keybind names are
unchanged to preserve existing settings. Command Extensions is not required
for normal use; it was used for development console experiments.

CONTROLS (defaults, rebindable in Mods)
F6: toggle tuning on/off using current settings.
F7: apply/reapply sliders and optional auto-apply to equipped weapons.
F8: restore tracked weapons and disarm auto-apply and infinite ammo.
F9: load next preset: Vanilla > Enhanced > Overpowered > Goodbye FPS > Vanilla.
    If sliders are custom, first selects Vanilla. Restores current weapon and
    disarms tuning; F7 (or F6) deliberately activates new settings.
F10: emergency restore of all currently tracked original properties, even
     if the game has recalculated them. Disarms tuning. It cannot recover
     deleted items or previously untracked changes. If reset fails, restart.
HUD notifications can be disabled. Console logs are always available.

TESTING
Single-player Gunzerking: infinite ammo, swapping, damage, projectiles, stat
restoration and legendary interactions passed in user testing.
Multiplayer as host: tested successfully; other player unaffected.
Multiplayer as client: tuning did not work; unsupported in v1.0.1.
Final package syntax checked; smoke-test before publishing.

LIMITATIONS
Only currently tracked/equipped weapons are targeted, not the whole inventory.
Extreme projectile/fire-rate settings can cause severe lag or a crash. Use
Goodbye FPS at your own risk. Camera recoil may remain. Some special weapons
may behave differently. Normal reset leaves game-recalculated properties alone;
F10 attempts the recorded originals while still tracked. Neither reset can
recover an item removed by game validation. Use disposable test gear and backups.
Multiplayer tuning works as host in testing. Joining another host is unsupported.
