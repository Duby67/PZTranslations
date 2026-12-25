# Русификаторы

Один каталог на оригинальный мод. Используйте короткий стабильный slug в нижнем регистре с дефисами.

```text
mods/<slug>/
├── mod.toml
├── README.md
├── CHANGELOG.md
└── translations/
```

Метаданные `mod.toml`:

| Поле | Тип | Значение |
| --- | --- | --- |
| `name` | Строка | Название русификатора. |
| `version` | Строка | Версия перевода в формате x.y.z. |
| `source_workshop_id` | Строка цифр | ID оригинального мода в Steam Workshop. |
| `game_build` | Строка | Версия игры, с которой проверена совместимость, или целевая версия с пометкой в README. |
| `source_version` | Строка, необязательно | Версия оригинала, если автор её указывает. |
| `translation_workshop_id` | Строка цифр, необязательно | ID собственной публикации после её создания. |

Не подставляйте вымышленные значения для ещё не опубликованного перевода. Каталог `translations/` содержит только редактируемые данные локализации. Если потребуются игровые хуки, выделите их отдельно в `runtime/` после проверки оригинала.

## Каталог

- [1VCESTANDARD](1vcestandard/)
- [amclub](amclub/)
- [better-auto-mechanics](better-auto-mechanics/)
- [BetterWalkieTalkies](betterwalkietalkies/)
- [BobrMinigun](bobrminigun/)
- [BuildingCraft](buildingcraft/)
- [damnlib](damnlib/)
- [DG_MIVehicles](dg-mivehicles/)
- [DRAW_ON_MAP](draw-on-map/)
- [DynamicHordeEventsB42](dynamichordeeventsb42/)
- [Elevators](elevators/)
- [FunctionalGutters](functionalgutters/)
- [HeavyOrdnance](heavyordnance/)
- [HereGoesTheSun](heregoesthesun/)
- [HGOEXP](hgoexp/)
- [HNDLBR_Preppers](hndlbr-preppers/)
- [isoContainers](isocontainers/)
- [Military_Tool_Kit](military-tool-kit/)
- [MiniHealthPanel](minihealthpanel/)
- [MoodleFramework](moodleframework/)
- [MoreDamagedObjects](moredamagedobjects/)
- [NeatLockpicking](neatlockpicking/)
- [NepWreckWorkingCars](nepwreckworkingcars/)
- [OCsPacking](ocspacking/)
- [phunsprinters2](phunsprinters2/)
- [ProximityInventory](proximityinventory/)
- [PushVehicle](pushvehicle/)
- [RepairableWindows](repairablewindows/)
- [RET_LethalStealth](ret-lethalstealth/)
- [rSemiTruck](rsemitruck/)
- [SapphCooking_B42](sapphcooking-b42/)
- [SaucedCarts](saucedcarts/)
- [SaucedTrolleys](saucedtrolleys/)
- [ShotgunTrajectory](shotguntrajectory/)
- [SmokingSoundsOverhaul](smokingsoundsoverhaul/)
- [StarlitLibrary](starlitlibrary/)
- [SWMG](swmg/)
- [TMMMB42.13+](tmmmb42-13/)
- [TombBodyCustom](tombbodycustom/)
- [TraitsAsSkills_MoreTraits](traitsasskills-moretraits/)
- [TrueActionsDancing](trueactionsdancing/)
- [TrueMoozic](truemoozic/)
- [TrueMusicJukebox](truemusicjukebox/)
- [TrueMusicRadio42](truemusicradio42/)
- [tsarslib](tsarslib/)
- [Tuna_VHS_Collector](tuna-vhs-collector/)
- [U.S. M4A1 Sherman Drive and Shoot by Papa_Chad](u-s-m4a1-sherman-drive-and-shoot-by-papa-chad/)
- [U.S. M998 Humvee by Papa_Chad](u-s-m998-humvee-by-papa-chad/)
- [UnseasonalWeather](unseasonalweather/)
- [VanillaFoodsExpanded](vanillafoodsexpanded/)
- [VehicleRepairOverhaul / VehicleSalvageOverhaulB42](vehiclerepairoverhaul/)
- [VMZNEW](vmznew/)
- [VVR](vvr/)
- [WayMoreCars](waymorecars/)
- [zReApoModernArmor](zreapomodernarmor/)
