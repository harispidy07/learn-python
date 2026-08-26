class Order:

    def __init__(
        self,
        order_id,
        user_id,
        items,
        total
    ):

        self.__order_id = order_id
        self.__user_id = user_id
        self.__items = items
        self.__total = total


    # Get Order ID
    def get_order_id(self):

        return self.__order_id


    # Get User ID
    def get_user_id(self):

        return self.__user_id


    # Get Items
    def get_items(self):

        return self.__items


    # Get Total
    def get_total(self):

        return self.__total


    # Display Order
    def display_order(self):

        print("\n==============================")
        print("          ORDER")
        print("==============================")

        print(
            "Order ID :",
            self.__order_id
        )

        print(
            "User ID  :",
            self.__user_id
        )

        print(
            "Total    : ₹",
            self.__total
        )
        