class Product:

    def __init__(
        self,
        product_id,
        name,
        category,
        price,
        stock
    ):

        self.__product_id = product_id
        self.__name = name
        self.__category = category
        self.__price = price
        self.__stock = stock


    # Get Product ID
    def get_product_id(self):

        return self.__product_id


    # Get Product Name
    def get_name(self):

        return self.__name


    # Get Category
    def get_category(self):

        return self.__category


    # Get Price
    def get_price(self):

        return self.__price


    # Get Stock
    def get_stock(self):

        return self.__stock


    # Reduce Stock
    def reduce_stock(self, quantity):

        if quantity <= self.__stock:

            self.__stock -= quantity

            return True

        return False


    # Add Stock
    def add_stock(self, quantity):

        self.__stock += quantity


    # Display Product
    def display_product(self):

        print("\n-------------------------")

        print(
            "Product ID :",
            self.__product_id
        )

        print(
            "Name       :",
            self.__name
        )

        print(
            "Category   :",
            self.__category
        )

        print(
            "Price      : ₹",
            self.__price
        )

        print(
            "Stock      :",
            self.__stock
        )
    def get_product_details(self):

        return {
            "product_id": self.__product_id,
            "name": self.__name,
            "category": self.__category,
            "price": self.__price,
            "stock": self.__stock
        }

class ElectronicProduct(Product):

    def display_product(self):

        print("\n===== ELECTRONIC PRODUCT =====")

        super().display_product()


class GroceryProduct(Product):

    def display_product(self):

        print("\n===== GROCERY PRODUCT =====")

        super().display_product()