from models.user import User
from utils.file_handler import (
    read_users,
    write_users
)


def register_user():

    print("\n===== USER REGISTRATION =====")

    user_id = input("Enter User ID: ")

    name =str( input("Enter Name: "))

    email = input("Enter Email: ")

    password = input("Enter Password: ")


    # Read existing users
    users = read_users()


    # Check duplicate User ID
    for user in users:

        if user["user_id"] == user_id:

            print("User already exists!")

            return


    # Create User object
    user = User(
        user_id,
        name,
        email,
        password
    )


    # Convert object to dictionary
    user_data = {

        "user_id": user.get_user_id(),

        "name": user.get_name(),

        "email": user.get_email(),

        "password": password
    }


    # Add user
    users.append(user_data)


    # Save users
    write_users(users)


    print("Registration successful!")

def login_user():

    print("\n===== USER LOGIN =====")

    email = input("Enter Email: ")

    password = input("Enter Password: ")

    users = read_users()

    for user in users:

        if (
            user["email"] == email
            and
            user["password"] == password
        ):

            print(
                "\nLogin successful!"
            )

            print(
                "Welcome,",
                user["name"]
            )

            return user

    print(
        "\nInvalid email or password!"
    )

    return None