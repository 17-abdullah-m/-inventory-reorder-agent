"""Estimate demand over supplier lead time and draft a replenishment list."""


def decide(d):
    import math
    orders = {}
    for sku, on_hand, daily, buffer in d["items"]:
        shortage = math.ceil(daily * d["lead_days"] + buffer - on_hand)
        if shortage > 0:
            orders[sku] = shortage
    return {"suggested_units": orders}
