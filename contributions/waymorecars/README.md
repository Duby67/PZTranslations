# More Car Features + Spawn Zones Expansion

Добавьте строку из [ContextMenu.json](ContextMenu.json) в одноимённый русский словарь [перевода Malevi4](https://steamcommunity.com/sharedfiles/filedetails/?id=3570260033). Сообщение появляется при разряженном или отсутствующем аккумуляторе.

## Настройки управления

В [оригинале](https://steamcommunity.com/sharedfiles/filedetails/?id=3520758551) подписи заданы в `ISClimbVehicle_Options.lua`. Для локализации автору нужно вынести их в `getText`. Подсказка о спуске на землю используется дважды.

| Английский текст | Русский перевод |
| --- | --- |
| Climbable Vehicles - Cars: | Подъём на машину: |
| Climb Up | Забраться на крышу |
| From the ground to the top of the vehicle. | Забраться с земли на крышу машины. |
| Drop Down | Спуститься |
| From the top of the vehicle to the ground. | Спуститься с крыши машины на землю. |
| Climbable Vehicles - Hatches/Sunroofs: | Подъём через люк: |
| Climb Up (Inside) | Забраться на крышу из салона |
| From the seat of the vehicle to the top. | Перебраться с сиденья на крышу машины. |
| Drop Down (Inside) | Спуститься в салон |
| From the top of the vehicle to the seat. | Перебраться с крыши машины на сиденье. |
| Drop Down (Outside) Conditional | Дополнительная клавиша для спуска наружу |
| Used in Combination with 'Drop Down (Outside)' keybind. If set to NONE, it only uses one key press for the 'Drop Down (Outside)' keybind. | Удерживайте вместе с клавишей «Спуститься наружу». Если клавиша не назначена, для спуска достаточно одного нажатия. |
| Drop Down (Outside) + Conditional (Above Option) | Спуститься наружу с дополнительной клавишей |
