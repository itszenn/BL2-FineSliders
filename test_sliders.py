import ast
import importlib
import re
import sys
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace as Obj
from unittest.mock import MagicMock as Mock

sdk = sys.modules["unrealsdk"] = Mock()
menu = sys.modules["Mods.ModMenu"] = Mock()
sys.modules["Mods"] = Obj(ModMenu=menu)


class SDKMod:
    IsEnabled = False

    def SettingsInputPressed(self, action):
        getattr(self, action)()
        self.IsEnabled = action == "Enable"


menu.SDKMod = SDKMod
settings_dir = TemporaryDirectory()
settings = Path(settings_dir.name) / "FineSliders.json"
menu.GetSettingsFilePath.return_value = str(settings)
import FineSliders as mod
menu.RegisterMod.assert_called_once_with(mod.instance)
assert mod.instance.Name == "FineSliders" and mod.instance.Author == "itszenn"
assert mod.instance.IsEnabled
assert mod.instance.SaveEnabledState == menu.EnabledSaveType.LoadWithSettings
source = Path(mod.__file__)
ast.parse(source.read_text(encoding="utf8"), feature_version=(3, 7))
# Willow2 v3.8 opens mod headers with the Windows system encoding.
with source.open(encoding="cp949") as script:
    assert re.search(r"from (\.\.ModMenu|Mods(\.\S+)?) import|BL2MOD\):", script.read(1024))
assert sdk.RunHook.call_count == 3
ui = Mock()
provider = Mock()
provider.Class.Name = "WillowScrollingListDataProviderKeyboardMouseOptions"
player = sdk.GetEngine().GamePlayers[0].Actor.PlayerInput

def slider(event, name, start, low, high):
    params = Obj(EventID=event, Caption="$WillowMenu.MenuOptionDisplayNames." + name,
                 StartingValue=start, MinValue=low, MaxValue=high, bDisabled=False)
    assert mod.add_slider(ui, None, params) is False
    return ui.AddSliderListItem.call_args.args[3:]

with TemporaryDirectory() as tmp:
    mod.SAVE = Path(tmp) / "sensitivity.txt"
    mod.ticks = None
    assert slider(129, "PlayerFOV", 105, 70, 110) == (105, 70, 120, 1)
    assert slider(121, "MouseSensitivity", 3, 10, 100) == (30, 10, 1000, 1)
    for ticks in [9, *range(10, 31), 555, 999, 1000, 1001, 17]:
        expected = min(1000, max(10, ticks))
        p = Obj(EventID=121, NewSliderValue=ticks, TheList=ui)
        assert mod.change_slider(provider, None, p) is False
        profile = expected // 10
        provider.HandleSliderChange.assert_called_with(121, profile, ui)
        assert player.MouseSensitivity == expected / 10
        mod.ticks = mod.load_ticks()
        assert slider(121, "MouseSensitivity", profile, 10, 100)[0] == expected
        player.MouseSensitivity = profile
        mod.restore(player, None, Obj(F=profile))
        assert player.MouseSensitivity == expected / 10
    assert mod.restore(player, None, Obj(F=20))
    assert mod.add_slider(ui, None, Obj(EventID=123))
    assert mod.change_slider(provider, None, Obj(EventID=129))
    mod.instance.SettingsInputPressed("Disable")
    assert mod.maximum is None and player.MouseSensitivity == 1
    assert sdk.RemoveHook.call_count == 3
    for target, key, _ in mod.HOOKS:
        sdk.RemoveHook.assert_any_call(target, key)
    mod.instance.SettingsInputPressed("Enable")
    assert sdk.RunHook.call_count == 6 and player.MouseSensitivity == 1.7
    mod.SAVE.write_text("bad")
    assert mod.load_ticks() is None
    assert not sdk.Log.call_args.args[0].startswith("[FineSliders] Sensitivity update failed")
settings.write_text('{"enabled": false}')
importlib.reload(mod)
assert not mod.instance.IsEnabled and sdk.RunHook.call_count == 6
settings_dir.cleanup()
print("PASS: registration, toggles, saved disable, CP949 scan, bounds, fractional input, reload")
