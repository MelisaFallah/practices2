from add_cala import*
from add_cala import add_product_id
import delete_cala
from show_cala import*
from delete_cala import*

while True:
    menu=input("1.Add product 2.Show product 3.Delete product 4.exit")
    while True:
        match menu:
            case "1":
                product_id =input("enter product id:")
                product_name = input("product name: ")
                product_brand = input("product brand: ")
                product_color = input("product color: ")
                product_cpu = input("product cpu: ")
                product_Ram = input("product ram: ")
                product_part_number = input("product partnumber")
                product_price = input("product price: ")
                add_product_id(cala_id=product_id,nam=product_name,brand=product_brand,color=product_color,cpu=product_cpu,RAM=product_Ram,part_num=product_part_number,gheymat=product_price)
                break
            
            case "2":
                show()
                continue

            case "3":
                cala_id=int(input("cala id baraye delete"))
                delete_cala(product_id=cala_id)
                break

            case "4":
                break
