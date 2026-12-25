# N&C's Narcotics

[Original mod on Steam Workshop](https://steamcommunity.com/sharedfiles/filedetails/?id=3404956403) · Project Zomboid Build 42.23.0

Suggested integration: merge the eight entries from [EN/UI.json](EN/UI.json) and [RU/UI.json](RU/UI.json) into the matching `42/media/lua/shared/Translate/{EN,RU}/UI.json` dictionaries. Do not replace the entire files.

### Lua integration

In `NnC_OnEat.lua`, use the `UI_NnC_Addict_*`, `UI_NnC_AddictStrong_*` and `UI_NnC_OD_*` keys in the corresponding `NnC_AddictLines`, `NnC_AddictLinesStrong` and `NnC_ODLines` lists, preserving their order. In single-player, call `getText()` before displaying a line. In multiplayer, pass the selected key in the `Warn` command and resolve it in `NnC_ModSync.lua` using the player's language. Retain the original plain-text fallback if a key is absent for compatibility with older servers.
