import os
import json


DATA_FOLDER = "data"


USERS_FILE = os.path.join(
    DATA_FOLDER,
    "users.json"
)

PRODUCTS_FILE = os.path.join(
    DATA_FOLDER,
    "products.json"
)

ORDERS_FILE = os.path.join(
    DATA_FOLDER,
    "orders.json"
)
CARTS_FILE = os.path.join(
    DATA_FOLDER,
    "cart.json"
)


# Create data folder
os.makedirs(
    DATA_FOLDER,
    exist_ok=True
)


# Create JSON file if it does not exist
def create_file(file_path):

    if not os.path.exists(file_path):

        with open(file_path, "w") as file:

            json.dump(
                [],
                file,
                indent=4
            )


create_file(USERS_FILE)
create_file(PRODUCTS_FILE)
create_file(ORDERS_FILE)
create_file(CARTS_FILE)

# Read JSON data
def read_data(file_path):

    with open(file_path, "r") as file:

        return json.load(file)


# Write JSON data
def write_data(file_path, data):

    with open(file_path, "w") as file:

        json.dump(
            data,
            file,
            indent=4
        )


# Users
def read_users():

    return read_data(USERS_FILE)


def write_users(users):

    write_data(
        USERS_FILE,
        users
    )


# Products
def read_products():

    return read_data(PRODUCTS_FILE)


def write_products(products):

    write_data(
        PRODUCTS_FILE,
        products
    )


# Orders
def read_orders():

    return read_data(ORDERS_FILE)


def write_orders(orders):

    write_data(
        ORDERS_FILE,
        orders
    )
def read_cart():

    return read_data(CARTS_FILE)


def write_cart(cart):

    write_data(
        CARTS_FILE,
        cart
    )