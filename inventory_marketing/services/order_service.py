from models.order import Order



from services.product_service import update_stock

from utils.file_handler import (
    read_orders,
    write_orders
)


# View Orders
def view_orders(user):

    orders = read_orders()


    print("\n===== MY ORDERS =====")

    found = False


    for order in orders:

        if order["user_id"] == user["user_id"]:

            print(
                "\n----------------------"
            )

            print(
                "Order ID:",
                order["order_id"]
            )

            print(
                "Total: ₹",
                order["total"]
            )

            print("Items:")


            for item in order["items"]:

                print(
                    "-",
                    item["name"],
                    "x",
                    item["quantity"]
                )


            found = True


    if not found:

        print(
            "No orders found!"
        )
        