import re


def get_positive_integer(message):

    while True:

        try:
            value = int(input(message))

            if value <= 0:
                print("Please enter a number greater than zero.")
            else:
                return value

        except ValueError:
            print("Invalid input! Please enter a valid number.")


def get_nonempty_input(message):

    while True:

        value = input(message).strip()

        if value:
            return value

        print("This field cannot be empty!")


def get_valid_email():

    while True:

        email = input("Enter email: ").strip()

        pattern = r"^[\w.-]+@[\w.-]+\.\w+$"

        if re.match(pattern, email):
            return email

        print("Invalid email format! Please try again.")