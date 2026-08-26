from models.user import User


from services.user_service import (
    register_user,
    login_user
)
from services.product_service import (
    display_products,
    search_product,
    view_product_details
)

current_user = None
# Main Menu
def show_menu():

    global current_user
    while True:

        print("\n================================")
        print("          ONLINE STORE")
        print("================================")

        print("1. Register")
        print("2. Login")
        print("3. View Products")
        print("4. Search Product")
        print("5. View Product Details")
        print("6. Logout ")
        print("7. Exit")
        choice = input(
            "Enter your choice: "
        )


        if choice == "1":

            register_user()


        elif choice == "2":

            current_user = login_user()


        elif choice == "3":

            display_products()


        elif choice == "4":

            search_product()

        elif choice == "5":

            view_product_details()

        elif choice == "6":

            if current_user is None:

                print(
                    "\nYou are not logged in!"
                )

            else:

                current_user = None

                print(
                    "\nLogout successful!"
                )
        elif choice == "7":

           print(
             "\nThank you for visiting!"
            )

           break


        else:
             print("\nInvalid choice!")


# Start the application
show_menu()
