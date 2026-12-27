products = {
    "hleb": {
        "cena": 100,
        "kolicina": 50
    },
    "pivo": {
        "cena": 180,
        "kolicina": 200
    }
}

action = None
while action not in ["ADD", "DELETE"]:
    print("What do you want to do?")
    print("Add a product, delete a product or update a product?")
    print("Input ADD, DELETE: __________")

    action = input().upper()
    print(action)

    if action == "ADD":
        added_product = input("Which product do you want to add?").lower()
        cena = input(f"You added {added_product}, now add it's cena ___.")
        kolicina = input(f"Add it's kolicina ___.")

        products[added_product] = {"cena": cena, "kolicina": kolicina}

        print(products)
        break
    elif action == "DELETE":
        deleted_product = input("Which product do you want to remove?")

        if deleted_product in products:
            del products[deleted_product]
            print("Product deleted")
            print(products)
        else:
            print("Product not found.")
        break
    else:
        print("Invalid action.")

