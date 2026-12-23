from time import monotonic
from mods_base import BoolOption, ButtonOption, NestedOption, SliderOption, build_mod, get_pc, keybind, hook
from unrealsdk.unreal import WeakPointer
from unrealsdk.hooks import Block, Type

multiplier = SliderOption('Damage Multiplier', 1, 1, 100, 1,
    description='Multiply base damage. 1 = stock. F7 applies.')
fire_rate = SliderOption('Fire Rate Multiplier', 1, 1, 20, 1,
    description='Divide base time between shots. 1 = stock. F7 applies.')
magazine = SliderOption('Magazine Multiplier', 1, 1, 100, 1,
    description='Multiply base and live magazine capacity. 1 = stock. Reload to fill extra capacity.')

projectiles = SliderOption('Projectile Multiplier', 1, 1, 50, 1,
    description='Multiply base and live projectiles per shot. 1 = stock. High settings can cause severe lag. F7 applies.')

spread_reduction = SliderOption('Spread Reduction (%)', 0, 0, 100, 5,
    description='Reduce base and live bullet spread. 0 = stock; 100 = zero spread. F7 applies. Does not change recoil.')

recoil_reduction = SliderOption('Recoil / Accuracy Kick Reduction (%)', 0, 0, 100, 5,
    description='Reduce per-shot accuracy impulse. 0 = stock; 100 = no accuracy kick. F7 applies. Camera recoil may remain.')

reload_speed = SliderOption('Reload Speed Multiplier', 1, 1, 20, 1,
    description='Divide base and live reload time. 1 = stock. F7 applies. F8 restores.')

elemental_damage = SliderOption('Elemental Damage Multiplier', 1, 1, 100, 1,
    description='Multiply base and live elemental status damage. 1 = stock. Does not add an element to non-elemental weapons.')

elemental_chance = SliderOption('Elemental Chance Multiplier', 1, 1, 20, 1,
    description='Multiply base and live status effect chance modifier. 1 = stock. Actual proc chance depends on the weapon and target.')

infinite_ammo = BoolOption('Infinite Ammo', False,
    description='F7 enables infinite magazine for the equipped weapon. F8 disables it. Offline testing only.')
auto_apply = BoolOption('Auto-Apply On Weapon Switch', False,
    description='Optional. F7 arms automatic tuning; F8 restores and disarms. Settings are remembered, activation is not. Offline play only.')
hud_notifications = BoolOption('HUD Notifications', True,
    description='Show short in-game messages for activation, reset and presets. Console logging remains available.')
auto_armed = False
session_active = False
_next_check = 0.0
ammo_active = False
_refilling = False

# Each record holds a weak weapon reference and its own original stats.
changes = []
last_primary = None
last_offhand = None
armed_settings = None


def notify(message, show=True):
    print(f'SyK0: {message}')
    if not show or not hud_notifications.value:
        return
    try:
        from ui_utils import show_hud_message
        pc = get_pc()
        if pc is not None and pc.Pawn is not None:
            show_hud_message('SyK0 Weapon Tuner', message, 2.5)
    except Exception as exc:
        print(f'SyK0: HUD notification unavailable: {exc}')


def resolve(ref):
    return ref() if ref is not None else None


def equipped_weapons():
    pc = get_pc()
    pawn = pc.Pawn if pc is not None else None
    if pawn is None:
        return None, None
    primary = getattr(pawn, 'Weapon', None)
    offhand = getattr(pawn, 'OffHandWeapon', None)
    return primary, offhand if offhand != primary else None


def record_for(weapon):
    return next((r for r in changes if resolve(r[0]) == weapon), None) if weapon is not None else None


def restore_record(record, force=False):
    ref, fields = record
    weapon = resolve(ref)
    if weapon is None:
        fields.clear()
    else:
        for name, (original, applied) in list(fields.items()):
            try:
                if force or getattr(weapon, name) == applied:
                    setattr(weapon, name, original)
                else:
                    print(f'SyK0: {name} changed by game; leaving it alone.')
                del fields[name]
            except Exception as exc:
                print(f'SyK0: restore failed for {name}: {exc}')
    if not fields:
        changes.remove(record)
        return True
    return False


def restore_stats(force=False):
    global ammo_active, last_primary, last_offhand
    ammo_active = False
    last_primary = last_offhand = None
    for record in list(changes):
        try:
            restore_record(record, force)
        except Exception as exc:
            print(f'SyK0: restore failed: {exc}')
    return not changes


def apply_to_weapon(weapon):
    if weapon is None or record_for(weapon) is not None:
        return
    fields_changed = {}
    changes.append((WeakPointer(weapon), fields_changed))
    fields = (
        ('InstantHitDamageBaseValue', multiplier, False),
        ('FireIntervalBaseValue', fire_rate, True),
        ('ClipSizeBaseValue', magazine, False),
        ('ClipSize', magazine, False),
        ('ProjectilesPerShotBaseValue', projectiles, False),
        ('ProjectilesPerShot', projectiles, False),
        ('SpreadBaseValue', spread_reduction, 'reduce'),
        ('Spread', spread_reduction, 'reduce'),
        ('PerShotAccuracyImpulseBaseValue', recoil_reduction, 'reduce'),
        ('PerShotAccuracyImpulse', recoil_reduction, 'reduce'),
        ('ReloadTimeBaseValue', reload_speed, True),
        ('ReloadTime', reload_speed, True),
        ('StatusEffectDamageBaseValue', elemental_damage, False),
        ('StatusEffectDamage', elemental_damage, False),
        ('StatusEffectChanceModifierBaseValue', elemental_chance, False),
        ('StatusEffectChanceModifier', elemental_chance, False),
    )
    # Snapshot all selected properties before changing any of them.
    originals = {}
    for name, option, mode in fields:
        if armed_settings[id(option)] != (0 if mode == 'reduce' else 1):
            try:
                originals[name] = getattr(weapon, name)
            except Exception as exc:
                print(f'SyK0: could not read {name}: {exc}')
    for name, option, mode in fields:
        factor = armed_settings[id(option)]
        if factor == (0 if mode == 'reduce' else 1) or name not in originals:
            continue
        try:
            original = originals[name]
            if not isinstance(original, (int, float)) or (original <= 0 and not (mode == 'reduce' and name.startswith('PerShotAccuracyImpulse'))):
                print(f'SyK0: unsupported or zero {name}; skipped.')
                continue
            if mode == 'reduce':
                target = original * (1 - factor / 100)
            else:
                target = original / factor if mode else original * factor
            if isinstance(original, int):
                target = max(0 if mode == 'reduce' else 1, int(round(target)))
            if name in ('ClipSizeBaseValue', 'ClipSize'):
                target = min(target, 10000)
            if name in ('ProjectilesPerShotBaseValue', 'ProjectilesPerShot'):
                target = max(1, int(round(target)))
            if mode is True:
                target = max(target, 0.005)
            setattr(weapon, name, target)
            fields_changed[name] = (original, getattr(weapon, name))
            print(f'SyK0: {name}: {original:g} -> {fields_changed[name][1]:g}.')
        except Exception as exc:
            print(f'SyK0: could not apply {name}: {exc}')
def sync_weapons(primary, offhand):
    global last_primary, last_offhand
    wanted = [w for w in (primary, offhand) if w is not None]
    for record in list(changes):
        if not any(resolve(record[0]) == w for w in wanted):
            if not restore_record(record):
                raise RuntimeError('Previous weapon restoration incomplete')
    for weapon in wanted:
        apply_to_weapon(weapon)
    last_primary = WeakPointer(primary) if primary is not None else None
    last_offhand = WeakPointer(offhand) if offhand is not None else None


def activate_stats():
    global auto_armed, session_active, _next_check, ammo_active, armed_settings
    auto_armed = bool(auto_apply.value)
    session_active = False
    try:
        if not restore_stats():
            raise RuntimeError('Previous restoration incomplete')
        primary, offhand = equipped_weapons()
        if primary is None:
            raise RuntimeError('Equip a weapon first')
        armed_settings = {id(o): int(o.value) for o in PRESET_OPTIONS}
        ammo_active = bool(infinite_ammo.value)
        sync_weapons(primary, offhand)
        session_active = bool(any(r[1] for r in changes) or ammo_active or auto_armed)
        if not session_active:
            restore_stats()
        _next_check = 0.0
        notify('Tuning ON' if session_active else 'Stock settings; no tuning active.')
        return True
    except Exception as exc:
        auto_armed = False
        restore_stats()
        notify(f'Apply stopped: {exc}')
        return False


@keybind('Apply Damage', 'F7')
def apply_stats():
    activate_stats()


def reset_stats(show=False, force=False):
    global auto_armed, session_active
    auto_armed = False
    session_active = False
    ok = restore_stats(force=force)
    if show:
        notify('Tuning OFF | original stats restored' if ok else 'Reset incomplete; try F10 or restart.')
    elif not ok:
        print('SyK0: reset incomplete; try F10 or restart.')
    return ok


@keybind('Restore Damage', 'F8')
def reset_keybind():
    reset_stats(show=True)


@keybind('Toggle Weapon Tuning', 'F6')
def master_toggle():
    if session_active or auto_armed or changes or ammo_active:
        reset_stats(show=True)
    else:
        activate_stats()


@keybind('Emergency Reset', 'F10')
def emergency_reset():
    # Restore only fields we actually recorded on the tracked weapon.
    # Unlike normal restoration, overwrite game-recalculated tracked fields.
    ok = reset_stats(force=True)
    notify('Emergency reset complete | tuning OFF' if ok else 'Emergency reset incomplete; restart the game.')


@hook('WillowGame.WillowGameViewportClient:Tick', Type.POST)
def auto_switch_tick(obj, args, ret, func):
    global auto_armed, session_active, _next_check
    if not session_active:
        return
    if auto_armed and not auto_apply.value:
        auto_armed = False
    now = monotonic()
    if now < _next_check:
        return
    _next_check = now + 0.1
    try:
        primary, offhand = equipped_weapons()
        if primary != resolve(last_primary) and not auto_armed:
            # Manual mode does not tune a newly selected primary weapon.
            reset_stats()
            return
        if primary != resolve(last_primary) or offhand != resolve(last_offhand):
            sync_weapons(primary, offhand)
            print('SyK0: equipped weapon set updated.')
    except Exception as exc:
        reset_stats()
        notify(f'Weapon tracking stopped: {exc}')


@hook('WillowGame.WillowWeapon:ConsumeAmmo', Type.PRE)
def refill_ammo(obj, args, ret, func):
    global _refilling, ammo_active
    if not ammo_active or not infinite_ammo.value or _refilling:
        return None
    try:
        primary, offhand = equipped_weapons()
        if record_for(obj) is None or (obj != primary and obj != offhand):
            return None
        _refilling = True
        try:
            obj.RefillClip()
        finally:
            _refilling = False
        return Block
    except Exception as exc:
        ammo_active = False
        print(f'SyK0: infinite ammo stopped: {exc}')
        return None


@hook('WillowGame.WillowPlayerController:ReturnToTitleScreen', Type.PRE)
def restore_before_title(*args):
    if changes or auto_armed:
        print('SyK0: restoring before returning to title.')
    reset_stats()


# Presets are one-shot actions, not a persistent mode: custom edits remain possible.
PRESET_OPTIONS = (
    multiplier, fire_rate, magazine, projectiles, spread_reduction,
    recoil_reduction, reload_speed, infinite_ammo, elemental_damage,
    elemental_chance,
)
PRESETS = {
    'Vanilla': (1, 1, 1, 1, 0, 0, 1, False, 1, 1),
    'Enhanced': (2, 1, 2, 1, 25, 25, 2, False, 2, 2),
    'Overpowered': (10, 5, 10, 5, 75, 75, 5, True, 10, 10),
    'Goodbye FPS': (100, 20, 100, 50, 100, 100, 20, True, 100, 20),
}


def load_preset(name):
    # Restore and disarm first, so changing a preset never silently changes
    # gameplay or auto-applies a mixture of old and new tuning values.
    if not reset_stats():
        notify('Preset not loaded; previous weapon restoration incomplete.')
        return False
    for option, value in zip(PRESET_OPTIONS, PRESETS[name]):
        option.value = value
    # Auto-apply preference is deliberately independent of presets.
    try:
        if multiplier.mod is not None:
            multiplier.mod.save_settings()
    except Exception as exc:
        print(f'SyK0: preset loaded but saving settings failed: {exc}')
    notify(f'{name} preset loaded. F7 applies.')
    return True


@keybind('Cycle Weapon Presets', 'F9')
def cycle_preset():
    # Match actual slider values, including custom edits. No separate stale index.
    names = tuple(PRESETS)
    current = tuple(o.value for o in PRESET_OPTIONS)
    index = next((i for i, name in enumerate(names) if PRESETS[name] == current), -1)
    # Loading only, even while active: requires deliberate F7 to apply extreme settings.
    load_preset(names[(index + 1) % len(names)])


presets_menu = NestedOption('Weapon Presets', [
    ButtonOption('Load Vanilla', on_press=lambda _: load_preset('Vanilla'),
        description='All multipliers stock, no reductions or infinite ammo. Restores and disarms the active weapon.'),
    ButtonOption('Load Enhanced', on_press=lambda _: load_preset('Enhanced'),
        description='Mild boosts: 2x damage, magazine, reload and elemental values, 25% spread and accuracy kick reduction.'),
    ButtonOption('Load Overpowered', on_press=lambda _: load_preset('Overpowered'),
        description='10x damage, 5x fire rate and projectiles, 10x magazine, 75% reductions, infinite ammo.'),
    ButtonOption('Load Goodbye FPS', on_press=lambda _: load_preset('Goodbye FPS'),
        description='Maximum sliders and infinite ammo. Extreme lag or crashes possible, especially with explosive weapons. F7 required.'),
], description='Load a tuning preset, then return to the sliders. Presets restore and disarm the current weapon; F7 applies the new settings.')



build_mod(
    name="SyK0's BL2 Mod",
    author='SyK0',
    version='1.0.1',
    description='Weapon tuner with Salvador Gunzerking support. F7 applies sliders and optional infinite ammo to equipped weapons; F8 restores stats and stops infinite ammo. Reload for extra capacity. Recoil slider reduces per-shot accuracy impulse, not necessarily camera recoil. Includes elemental damage and chance multipliers. Optional auto-apply restores the previous weapon and tunes the newly equipped one; F7 arms and F8 disarms it. Four editable presets; selecting one restores and disarms before loading settings. F6 toggles tuning; F9 cycles presets (F7 applies); F10 emergency reset. Optional HUD messages. High projectile counts can cause extreme lag or crashes. Restore before saving. Single-player and multiplayer as host tested. Joining another host is unsupported.',
    options=[presets_menu, multiplier, fire_rate, magazine, projectiles, spread_reduction, recoil_reduction, reload_speed, elemental_damage, elemental_chance, infinite_ammo, auto_apply, hud_notifications],
    keybinds=[apply_stats, reset_keybind, master_toggle, cycle_preset, emergency_reset],
    hooks=[restore_before_title, refill_ammo, auto_switch_tick],
    on_disable=reset_stats,
)
