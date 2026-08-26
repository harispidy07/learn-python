from models.product import (
    Product,
    ElectronicProduct
)

from utils.file_handler import (
    read_products,
    write_products
)


# Get products
def get_products():

    data = read_products()

    products = []

    for item in data:

        if item["category"] == "Electronics":

            product = ElectronicProduct(
                item["product_id"],
                item["name"],
                item["category"],
                item["price"],
                item["stock"]
            )

        else:

            product = Product(
                item["product_id"],
                item["name"],
                item["category"],
                item["price"],
                item["stock"]
            )

        products.append(product)

    return products


# Display all products
def display_products():

    products = get_products()

    print("\n===== ALL PRODUCTS =====")

    for product in products:

        product.display_product()


# Search product
def search_product():

    search = input(
        "\nEnter product name or category: "
    ).lower()

    products = get_products()

    found = False

    for product in products:

        if (
            search in product.get_name().lower()
            or
            search in product.get_category().lower()
        ):

            product.display_product()

            found = True

    if not found:

        print(
            "No matching product found!"
        )


# Update product stock
def update_stock(
    product_id,
    quantity
):

    products = read_products()

    for product in products:

        if product["product_id"] == product_id:

            if quantity > product["stock"]:

                return False

            product["stock"] -= quantity

            write_products(products)

            return True

    return False


# View product details
def view_product_details():

    product_id = input(
        "\nEnter Product ID: "
    )

    products = get_products()

    for product in products:

        if product.get_product_id() == product_id:

            details = product.get_product_details()

            print("\n===== PRODUCT DETAILS =====")

            print(
                "Product ID :",
                details["product_id"]
            )

            print(
                "Name       :",
                details["name"]
            )

            print(
                "Category   :",
                details["category"]
            )

            print(
                "Price      : ₹",
                details["price"]
            )

            print(
                "Available Stock:",
                details["stock"]
            )

            return

    print(
        "Product not found!"
    )
    