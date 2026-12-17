SyK0's Weapon Tuner — 1.0.0 (initial public release)
Author: SyK0 | Borderlands 2 PC | Offline single-player

INSTALL
Restore your current weapon with F8 before quitting BL2. Keep a save backup
and the previous mod ZIP. With BL2 closed, copy the syk0_bl2_mod folder into
Borderlands 2/sdk_mods and replace the existing __init__.py. Do not install
both versions in separate folders. Requires Willow2 PythonSDK Mod Manager
(the SDK used in development was v3.8 Slammer, Mods Base 1.12, UI Utils 1.5).
Enable SyK0's BL2 Mod in Mods. The in-game name and old keybind names are
unchanged to preserve existing settings. Command Extensions is not required
for normal use; it was used for development console experiments.

CONTROLS (defaults, rebindable in Mods)
F6: toggle tuning on/off using current settings.
F7: apply/reapply sliders and optional auto-apply to equipped weapon.
F8: restore tracked weapon and disarm auto-apply and infinite ammo.
F9: load next preset: Vanilla > Enhanced > Overpowered > Goodbye FPS > Vanilla.
    If sliders are custom, first selects Vanilla. Restores current weapon and
    disarms tuning; F7 (or F6) deliberately activates new settings.
F10: emergency restore of all currently tracked original properties, even
     if the game has recalculated them. Disarms tuning. It cannot recover
     deleted items or previously untracked changes. If reset fails, restart.
HUD notifications can be disabled. Console logs are always available.

TEST BEFORE PUBLIC RELEASE
[ ] F6 on/off, F7 repeated (no stacking), F8 returns to normal.
[ ] F9 cycles all four, updates sliders, does not activate by itself.
[ ] F10 restores all tracked stats and stops auto-apply/infinite ammo.
[ ] HUD notices visible in gameplay; disabling notices leaves controls working.
[ ] Auto-apply swaps between pistol and shotgun; both restore when appropriate.
[ ] Test elemental and non-elemental guns, launchers, burst and special guns.
[ ] Test another character; Salvador dual wield is not explicitly supported.
[ ] Save and reload after F8; settings retained, tuning off, items intact.
[ ] Save/quit while active on disposable test save; verify restoration.
[ ] Disable/re-enable mod; no automatic activation; check console for errors.

LIMITATIONS
Only the currently tracked/equipped weapon is targeted, not the whole inventory.
Extreme projectile/fire-rate settings can cause severe lag or a crash. Use
Goodbye FPS at your own risk. Camera recoil may remain. Some special weapons
may behave differently. Normal reset leaves game-recalculated properties alone;
F10 attempts the recorded originals while still tracked. Neither reset can
recover an item removed by game validation. Use disposable test gear and backups.
Offline single-player intended; no multiplayer compatibility guarantee.
This release retains the RC1 gameplay code with a version-label change.
Features were developed and tested incrementally in BL2 on Windows/Steam;
comprehensive cross-character, weapon and compatibility testing remains pending.

CREDITS AND DISCLOSURE
SyK0: project direction, in-game experiments and testing. ChatGPT (OpenAI):
generated the Python implementation and documentation. Thanks to bl-sdk
contributors for Willow2 PythonSDK, required separately:
https://bl-sdk.github.io/willow2-mod-db/
No SDK binaries or game files are included. This is an unofficial mod.
