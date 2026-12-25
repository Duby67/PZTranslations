# Vehicle Repair / Salvage Overhaul

[Source repository](https://github.com/ThisIsSP4RTAN/PZ-VehicleRepairOverhaul) · Project Zomboid Build 42.23.0

[Source revision](https://github.com/ThisIsSP4RTAN/PZ-VehicleRepairOverhaul/tree/4930ce8c4b5ef6687ce359d1b99996f3232ff47c).

Each module has its own RU dictionary directory at `common/media/lua/shared/Translate/RU/`.

| Translation files | Original module directory |
| --- | --- |
| [VehicleRepairOverhaul](VehicleRepairOverhaul/) | `Vehicle Repair Overhaul` |
| [VehicleSalvageOverhaulB42](VehicleSalvageOverhaulB42/) | `Vehicle Repair Overhaul - Vehicle Salvage Overhaul` |

Update only the JSON dictionaries supplied in each directory; keep the existing `ItemName.json`. Both modules use a welding mask label. The salvage module contains AVCS keys for permission and vehicle-owner messages; check that these do not conflict with AVCS's own localization.
