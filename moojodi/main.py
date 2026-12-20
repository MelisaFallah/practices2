from daramad import *
from hazine import *
from mojoodi import *

while True:

    menu = input("1.daramad  2.hazine  3.mojoodi  4.exit: ")

    match menu:

        case "1":
            daryaft = int(input("Enter your daramad: "))
            varizi(daryaft)

        case "2":
            kharj = int(input("Enter your hazine: "))
            hazine(kharj)

        case "3":
            kol_daramad = sum(list_daramad)
            kol_hazine = sum(list_hazine)

            mojoodi = hesab_kardan_mojoodi(
                kol_daramad, kol_hazine
            )

            print("Mojoodi hesab shoma:", mojoodi)

        case "4":
            print("Goodbye!")
            break

        case _:
            print("Invalid choice! Try again!")
            