# Military Tool Kit и Sherman

Дополнение для [перевода Gergaziy](https://steamcommunity.com/sharedfiles/filedetails/?id=3786187730) версии 2.0.0, Build 42.23.0.

Добавьте семь записей в существующий `media/lua/shared/Translate/RU/ItemName.json`. Шесть относятся к [Military Tool Kit](https://steamcommunity.com/sharedfiles/filedetails/?id=2705406713), ещё одна — к глушителю [M4 Sherman](https://steamcommunity.com/sharedfiles/filedetails/?id=3783055980).

## Строки для автора Military Tool Kit

Следующие надписи заданы в Lua. Для перевода автору оригинала нужно вынести их в `getText`.

| Файл | Строка | Перевод |
| --- | --- | --- |
| `Papa_Chad_ModOptions.lua` | Fire Coaxial Weapon | Огонь из спаренного пулемёта |
| `Papa_Chad_ModOptions.lua` | Disable PvP Damage (Tank) | Отключить урон от танка в PvP |
| `Papa_Chad_Vehicle_Functions.lua` | THE WEAPON IS LOAD YOOO | Оружие уже заряжено! |
| `Papa_Chad_Tank_Cannon.lua` | No ammo in AmmoStor! | В боеукладке нет подходящих боеприпасов! |

Проверьте в игре названия боеприпасов, вооружения и глушителя. После адаптации Lua проверьте настройки и обе попытки зарядки при занятом орудии и при отсутствии подходящих боеприпасов.
