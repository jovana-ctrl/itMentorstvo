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
    print("Input ADD, DELETE: __________")

    action = input().upper()

    if action == "ADD":

        added_product = input("Which product do you want to add?").lower()

        if added_product in products:
        # Proverava da li proizvod postoji, ako postoji - dodaje na kolicinu

            kolicina = int(input(f"Add it's 'kolicina' ___"))
            products[added_product]["kolicina"] += kolicina
            print(products)
        else:
        # Ako proizvod ne postoji - pravi ga

            cena = int(input(f"You added {added_product}, now add it's 'cena' ___"))
            kolicina = int(input(f"Add it's 'kolicina' ___"))
            products[added_product] = {"cena": cena, "kolicina": kolicina}

        exit()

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
