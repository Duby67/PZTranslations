# More Traits Definitive

[Original mod on Steam Workshop](https://steamcommunity.com/sharedfiles/filedetails/?id=3799050151) · Project Zomboid Build 42.23.0

Replace `42.0/media/lua/shared/Translate/RU/UI.json` in `moreTraitsDefinitive` with [UI.json](UI.json). It retains the existing dictionary and improves a context menu entry and four missing-material tooltips.

Optional: localize the hardcoded message in `MT_PZAPIOptions.lua` with `getText("UI_MoreTraits_Options_ClientOnly")`. Add the following entries to EN and RU if implementing this change (the key is not included in the dictionary):

| English | Russian |
| --- | --- |
| Changes made here are purely client-side. | Эти изменения действуют только на вашем клиенте. |
