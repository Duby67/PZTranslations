local function applyColors()
    local ru = CHStatusHUD_UI_STRINGS and CHStatusHUD_UI_STRINGS.RU
    if not ru or Translator.getLanguage():name() ~= "RU" then return end
    ru.ColorLime = getTextOrNull("UI_HordeCoopRU_CHStatusHUD_Lime") or ru.ColorLime
    ru.ColorAmber = getTextOrNull("UI_HordeCoopRU_CHStatusHUD_Amber") or ru.ColorAmber
    ru.ColorCyan = getTextOrNull("UI_HordeCoopRU_CHStatusHUD_Cyan") or ru.ColorCyan
    ru.ColorRose = getTextOrNull("UI_HordeCoopRU_CHStatusHUD_Rose") or ru.ColorRose
    ru.ColorViolet = getTextOrNull("UI_HordeCoopRU_CHStatusHUD_Violet") or ru.ColorViolet
    ru.ColorSlate = getTextOrNull("UI_HordeCoopRU_CHStatusHUD_Slate") or ru.ColorSlate
end

applyColors()
Events.OnGameBoot.Add(applyColors)
Events.OnGameStart.Add(applyColors)
