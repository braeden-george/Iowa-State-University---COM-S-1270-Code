def shippingCosts(weight):
    if weight <= 2:
        cost = 10.0
    else:
        cost = 10.0 + (weight - 2) * 8.0
    if cost > 25.0:
        cost == 25.0
    return cost
