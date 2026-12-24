product_list = []
while len(product_list) < 3:
    product = input("Enter product name: ")
    if product == "":
        continue
    product_list.append(product)

print(product_list)