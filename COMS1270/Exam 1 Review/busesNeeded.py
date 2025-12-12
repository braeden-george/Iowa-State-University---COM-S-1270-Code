def busesNeeded(total_people):
    if total_people % 50 == 0:
        buses = total_people/50
    else:
        buses = total_people//50 + 1
    return buses