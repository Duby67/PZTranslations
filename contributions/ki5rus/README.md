# Дополнение для KI5RUS

[Перевод Malevi4](https://steamcommunity.com/sharedfiles/filedetails/?id=3478743546), Build 42.23.0.

В каждом JSON только новые пары ключей и значений. Добавьте их в одноимённые файлы каталога `media/lua/shared/Translate/RU/`, сохранив существующие записи.

- [Chevrolet Camaro](https://steamcommunity.com/sharedfiles/filedetails/?id=2991201484) — 9 строк для The Big Bad Wolf, багажника Nomad, отвалов и настройки появления. Для отвала с шипами взято имя рецепта из скрипта `69camaroMakeFrontSpikedPlow`. В английском словаре опечатка `Spoiked`.
- [Chevrolet Silverado PW](https://steamcommunity.com/sharedfiles/filedetails/?id=3152529790) — название машины, передний бампер, крышка кузова со спойлером и козырёк.
- [that DAMN Library](https://steamcommunity.com/sharedfiles/filedetails/?id=3171167894) — две шины для Buick GSX Rallye и Oldsmobile 442 в `ItemName.json`.

## Подсказки для автора оригиналов

Обе строки заданы прямо в клиентском Lua. Для перевода через JSON автору нужно вынести их в `getText`. До этого момента сохраняем формулировки здесь.

- [80mankat1](https://steamcommunity.com/sharedfiles/filedetails/?id=3248388837), `80manKat1_PartInfo.lua` — `<ORANGE>` Чтобы снять эту деталь, сначала уберите канистру, палатку и генератор.
- [85chevystepvan](https://steamcommunity.com/sharedfiles/filedetails/?id=3614034284), `85chevyStepVan_PartInfo.lua` — `<ORANGE>` Чтобы снять эту деталь, сначала уберите запасные колёса, канистру, палатку и генератор.


## Изготовление форм в that DAMN Library

В `DAMN_damnCraft.lua` автору оригинала нужно вынести четыре части названий и реплику персонажа в `getText`. При сборке названия сохраняйте пробел перед добавляемой частью.

| Исходная строка | Перевод |
| --- | --- |
| Plaster Mold | — гипсовая форма |
| Negative Mold | — обратная форма |
| in Negative Filled Mold | в заполненной обратной форме |
| Failed mess | Испорченная заготовка |
| What did i expect? | А чего я ждал? |
