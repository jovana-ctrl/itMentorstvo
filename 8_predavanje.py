products = {
    "hleb": {
        "price": 100,
        "amount": 50
    },
    "pivo": {
        "price": 180,
        "amount": 200
    }
}

possible_actions = ["ADD", "DELETE", "VIEW", "HISTORY", "DELETEALL", "SEELATEST", "HIGHESTPRICE", "QUIT"]
history = []

action = None
while action not in possible_actions:
    print("What do you want to do?")
    print("Input choice: " + ", ".join(possible_actions))
    #print(*(i + "," for i in possible_actions))

    action = input().upper()

    if action == "ADD":

        added_product = input("Which product do you want to add?").lower()

        if added_product in products:
        # Proverava da li proizvod postoji, ako postoji - dodaje na kolicinu

            amount = int(input(f"Add it's amount: "))
            products[added_product]["amount"] += int(amount)
            print(products)

            msg = f"Product {added_product} amount was modified: {products[added_product]["amount"]}"
            history.append(msg)

        elif added_product not in products:
        # Ako proizvod ne postoji - pravi ga

            price = input(f"You added {added_product}, now add it's price: ")
            amount = input(f"Add it's amount: ")
            products[added_product] = {"price": int(price), "amount": int(amount)}

            print(products)

            msg = f"Added a new product: {added_product}: {products[added_product]}"
            history.append(msg)

        action = None

    elif action == "DELETE":
        deleted_product = input("Which product do you want to remove?")

        if deleted_product in products:
            del products[deleted_product]
            print(f"Product {deleted_product} deleted")
            print(products)

            msg = f"Product {deleted_product} deleted"
            history.append(msg)

        else:
            print("Product not found.")
            msg = f"Searched for product {deleted_product} that was not found."
            history.append(msg)

        action = None

    elif action == "VIEW":
        for product in products.keys():
            print(f"-{product}")

        action = None

    elif action == "HISTORY":
        print(history)
        action = None

    elif action == "DELETEALL":
        products = {}

        action = None

        msg = f"All products deleted."
        history.append(msg)

    elif action == "SEELATEST":
        print(list(products.items())[-1])

        action = None

    elif action == "HIGHESTPRICE":

        highest_value_product= None
        highest_value = 0

        for product in products:
            if highest_value < products[product]["price"]:
                highest_value = products[product]["price"]
            highest_value_product= product

        print(f"Highest price: {highest_value_product} -> {highest_value}RSD")

        action = None

    elif action == "QUIT":
        exit()

    else:
        print("Invalid action.")
