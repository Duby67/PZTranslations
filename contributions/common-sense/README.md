# Common Sense

[Steam Workshop](https://steamcommunity.com/sharedfiles/filedetails/?id=2875848298) · Project Zomboid 42.23.0

The proposed Russian dictionaries cover the 45 entries in the English text files under `42.0/media/lua/shared/Translate/EN`. They repair garbled text in recipes and tooltips, clarify the washing menu and preserve the strength placeholder and sandbox line breaks. The recipe dictionary also retains two sheet recipes from the Russian files only. Recipe IDs omit the legacy `Recipe_` prefix for JSON.

For a JSON migration, please merge the relevant entries into the matching RU dictionaries. The older `PryAllDoors` strings are included for parity with English even though the current sandbox settings use separate door options.

## Optional pain reactions

The seven proposed keys in `EN/UI.json` and `RU/UI.json` correspond to the existing reactions in `media/lua/client/ISUI/Overrides/BB_CS_OnCraft.lua`, in order. To use them, the existing random selection could stay in place and the message could be resolved when the character speaks.

```lua
playerObj:Say(getTextOrNull("UI_CommonSense_Pain" .. randomIndex) or painDialogue[randomIndex])
```
