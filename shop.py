

products = {
    "1": {"name": "mascara", "price": 1200, "inventory": 0},
    "2": {"name": "lipplomp", "price": 2100, "inventory": 0},
    "3": {"name": "eyeliner", "price": 800, "inventtory": 0},
    "4": {"name": "lipstick", "price": 900, "inventory": 0},
    "5": {"name": "highlighter", "price": 1700, "inventory": 0},
    "6": {"name": "concealer", "price": 2800, "inventory": 0},
    "7": {"name": "fixing powder", "price": 900, "inventory": 0}
}

while True:

    menu = input("""
    1.Add product
    2.Delete product
    3.Change price
    4.increase or decrease inventory
    5.Show unavailable products
    6.Calculate the total inventory value
    7.Search product
    8.Show all products
    9.Exit

    Choose an option: """)

    match menu:

        case "1":
            product_id = input("Enter product id: ")

            if product_id in products:
                print("Mahsool ghablan vojood darad!")

            else:
                name = input("Product name: ")
                price = int(input("Product price: "))
                inventory = int(input("Product inventory: "))

                products[product_id] = {
                    "name": name,
                    "price": price,
                    "inventory": inventory
                }

                print("Mahsool ba movafaghiyat ezafe shod!")

        case "2":
            product_id = input("Enter product id: ")

            if product_id in products:
                del products[product_id]
                print("Mahsool ba movafaghiyat hazf shod!")

            else:
                print("Mahsool yaft nashod!")

        case "3":
            product_id = input("Enter product id: ")

            if product_id in products:
                new_price = int(input("Enter new price: "))
                products[product_id]["price"] = new_price

                print("Gheymat ba movafaghiyat taghir kard!")

            else:
                print("Mahsool yaft nashod!")

        case "4":
            product_id = input("Enter product id: ")

            if product_id in products:

                choice = input("1.Increase  2.Decrease: ")

                if choice == "1":
                    amount = int(input("Enter amount: "))
                    products[product_id]["inventory"] += amount

                    print("Mojoodi afzayesh yaft!")

                elif choice == "2":
                    amount = int(input("Enter amount: "))

                    if amount <= products[product_id]["inventory"]:
                        products[product_id]["inventory"] -= amount
                        print("Mojoodi kahesh yaft!")

                    else:
                        print("Mojoodi kafi nist!")

                else:
                    print("Entekhab namotabar ast!")

            else:
                print("Mahsool yaft nashod!")

        case "5":
            for product_id in products:

                if products[product_id]["inventory"] == 0:
                    print(products[product_id]["name"])

        case "6":
            total_value = 0

            for product_id in products:
                total_value += (
                    products[product_id]["price"] *
                    products[product_id]["inventory"]
                )

            print("Arzesh kole anbar:", total_value)

        case "7":
            search = input("Enter product id or name: ")

            if search in products:
                print(products[search])

            else:
                found = False

                for product_id in products:
                    if products[product_id]["name"] == search:
                        print(products[product_id])
                        found = True

                if found == False:
                    print("Mahsool yaft nashod!")

        case "8":
            for product_id in products:
                print(product_id, products[product_id])

        case "9":
            print("Barname be payan resid!")
            break

        case _:
            print("Entekhab namotabar ast!")