"""FineSliders for Borderlands 2. Keep this file ASCII for Willow2's locale-based scan."""
from pathlib import Path

from Mods.ModMenu import EnabledSaveType, Game, GetSettingsFilePath, ModTypes, RegisterMod, SDKMod
import unrealsdk as sdk


MOUSE = 121
FOV = 129
OPTIONS = "WillowGame.WillowScrollingListDataProviderOptionsBase."
SAVE = Path(__file__).with_name("sensitivity.txt")
PREFIX = "[FineSliders] "


def load_ticks():
    try:
        value = int(SAVE.read_text(encoding="ascii"))
        if 10 <= value <= 100000:
            return value
    except FileNotFoundError:
        pass
    except (ValueError, OSError) as exc:
        sdk.Log(PREFIX + "Could not read sensitivity: " + str(exc))
    return None


ticks = load_ticks()
maximum = None


def save_ticks(value):
    global ticks
    ticks = value
    try:
        tmp = SAVE.with_suffix(".tmp")
        tmp.write_text(str(value), encoding="ascii")
        tmp.replace(SAVE)
    except OSError as exc:
        sdk.Log(PREFIX + "Session only, could not save: " + str(exc))


def matches(integer):
    # The stock profile retains the whole part, never the scaled UI number.
    return ticks is not None and integer == ticks // 10


def add_slider(caller, function, params):
    global maximum
    event = params.EventID
    if event not in (FOV, MOUSE):
        return True
    caption = str(params.Caption)
    key = caption.rsplit(".", 1)[-1].strip().lower()
    start = params.StartingValue
    if event == FOV and key in ("playerfov", "field of view", "fov", "\uc2dc\uc57c\uac01", "\uc2dc\uc57c"):
        low, high = params.MinValue, 120
    elif event == MOUSE and key in ("mousesensitivity", "mouse sensitivity", "\ub9c8\uc6b0\uc2a4 \uac10\ub3c4"):
        low, high = 10, round(params.MaxValue * 10)
        # A $WillowMenu localization key cannot have a suffix appended.
        caption = ("MOUSE SENSITIVITY" if caption.startswith("$") else caption) + " (x0.1)"
        start = ticks if matches(start) else round(start * 10)
    else:
        return True
    args = (event, caption, params.bDisabled, min(high, max(low, start)), low, high, 1)
    try:
        sdk.DoInjectedCallNext()
        caller.AddSliderListItem(*args)
    except Exception as exc:
        sdk.Log(PREFIX + "Original slider retained: " + str(exc))
        return True
    if event == MOUSE:
        maximum = high
    sdk.Log(PREFIX + "Slider {}: {}..{}".format(event, low, high))
    return False


def change_slider(caller, function, params):
    if (params.EventID != MOUSE or maximum is None or
            caller.Class.Name != "WillowScrollingListDataProviderKeyboardMouseOptions"):
        return True
    # OnSliderValueChange and HandleSliderChange both receive integers.
    value = min(maximum, max(10, params.NewSliderValue))
    try:
        args = (MOUSE, value // 10, params.TheList)
        sdk.DoInjectedCallNext()
        caller.HandleSliderChange(*args)
        save_ticks(value)
        player_input = sdk.GetEngine().GamePlayers[0].Actor.PlayerInput
        if player_input is not None:
            player_input.MouseSensitivity = value / 10.0
    except Exception as exc:
        sdk.Log(PREFIX + "Sensitivity update failed: " + str(exc))
    # Never forward scaled ticks to the profile, even on failure.
    return False


def restore(caller, function, params):
    # SetSettingsFromProfile calls PlayerInput.SetSensitivity(float F).
    if matches(params.F) and ticks % 10:
        caller.MouseSensitivity = ticks / 10.0
        return False
    return True


HOOKS = (
    ("WillowGame.WillowScrollingList.AddSliderListItem", "FineSliders.Add", add_slider),
    (OPTIONS + "HandleSliderChange", "FineSliders.Change", change_slider),
    ("Engine.PlayerInput.SetSensitivity", "FineSliders.Restore", restore),
)


class FineSliders(SDKMod):
    Name = "FineSliders"
    Author = "itszenn"
    Version = "1.1.0"
    SupportedGames = Game.BL2
    Types = ModTypes.Utility
    SaveEnabledState = EnabledSaveType.LoadWithSettings
    Description = (
        "Raise FOV to 120 and adjust mouse sensitivity in steps of 0.1. "
        "Divide the displayed mouse value by 10 (15 = 1.5). "
        "Reopen Options after toggling."
    )

    def Enable(self):
        for target, key, callback in HOOKS:
            sdk.RunHook(target, key, callback)
        self._sync_input(True)
        sdk.Log(PREFIX + "Enabled")

    def Disable(self):
        global maximum
        for target, key, _ in HOOKS:
            sdk.RemoveHook(target, key)
        maximum = None
        self._sync_input(False)
        sdk.Log(PREFIX + "Disabled")

    @staticmethod
    def _sync_input(enabled):
        # During startup there may be no player yet. The profile hook handles that case.
        if ticks is None or not ticks % 10:
            return
        try:
            player = sdk.GetEngine().GamePlayers[0].Actor.PlayerInput
            whole, precise = ticks // 10, ticks / 10.0
            before, after = (whole, precise) if enabled else (precise, whole)
            if player is not None and abs(player.MouseSensitivity - before) < 0.0001:
                player.MouseSensitivity = after
        except (AttributeError, IndexError, RuntimeError, ValueError):
            pass


instance = FineSliders()
RegisterMod(instance)
# Preserve the always-on behavior of v1.0 until the user saves a preference.
if not instance.IsEnabled and not Path(GetSettingsFilePath(instance)).exists():
    if hasattr(instance, "new_mod_obj"):
        instance.Enable()
    else:
        instance.SettingsInputPressed("Enable")
sdk.Log(PREFIX + "Registered " + instance.Version)
