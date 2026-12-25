-- Both mods register their cart types during shared Lua loading.
local function localizeCart(fullType, prefix)
    local cart = SaucedCarts.getCartDataByType(fullType)
    if not cart then return end
    cart.name = getTextOrNull(prefix .. "_Name") or cart.name
    cart.description = getTextOrNull(prefix .. "_Description") or cart.description
end

Events.OnGameStart.Add(function()
    if not SaucedCarts or not SaucedCarts.getCartDataByType then return end
    localizeCart("SaucedCarts.ShoppingCart", "UI_HordeCoopRU_ShoppingCart")
    localizeCart("SaucedTrolley.TrolleyCart", "UI_HordeCoopRU_TrolleyCart")
end)
