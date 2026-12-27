proizvod = {
    "Maxi" : {
        "Hleb": 100,
        "Mleko": 125,
        "Senf":  102
    },
    "Idea" : {
        "Jaja": 179,
        "Mleko": 155,
        "Hleb": 82
    },
    "Lidl" : {
        "Senf": 89,
        "Mleko": 195,
        "Hleb": 145}
}


selected_item_total = 0
num_of_items = 0

for shop_name, items in proizvod.items():
    for key, value in items.items():
        if key == "Hleb" in items:
            print(f"{shop_name}: {key} je {items[key]} RSD")
            selected_item_total += items[key]
            num_of_items += 1

## DOMACI
highest_price = max(items["Hleb"] for items in proizvod.values())


print("-"*20)
print(f"{shop_name} has the highest price: {highest_price} RSD")
print(f"Average price is: {round((selected_item_total / num_of_items), 2)} RSD")




