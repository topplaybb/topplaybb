# Name: Ricardo Alvarez Davila
# Date: December 8, 2026
# Class: CS 31 - 72473
# Assignment: Code Practice Lab 9 (Exercise 10-1: Enhance the Create Account program)

def get_valid_full_name():
    """Prompts the user until a full name (first and last) is entered."""
    while True:
        name = input("Enter full name:       ").strip()
        if " " in name:
            return name
        else:
            print("You must enter your full name.")


def get_valid_password():
    """Prompts the user until a valid password is entered (8+ chars, 1 digit, 1 uppercase)."""
    while True:
        password = input("Enter password:        ").strip()
        digit = False
        cap_letter = False
        for char in password:
            if char.isdigit():
                digit = True
            elif char.isupper():
                cap_letter = True
        if not digit or not cap_letter or len(password) < 8:
            print("Password must be 8 characters or more \n"
                  "with at least one digit and one uppercase letter.")
        else:
            return password


def get_valid_email():
    """Prompts the user until an email containing '@' and ending with '.com' is entered."""
    while True:
        email = input("Enter email address:   ").strip()
        if "@" in email and email.lower().endswith(".com"):
            return email
        else:
            print("Please enter a valid email address.")


def get_valid_phone():
    """Strips formatting characters, verifies 10 digits, and returns formatted as XXX.XXX.XXXX."""
    while True:
        phone = input("Enter phone number:    ").strip()
        
        # Remove spaces, dashes, parentheses, and periods
        for char in [" ", "-", "(", ")", "."]:
            phone = phone.replace(char, "")
            
        # Verify the cleaned string consists of exactly 10 digits
        if len(phone) == 10 and phone.isdigit():
            # Format with dots (e.g., 555.555.5555)
            formatted_phone = f"{phone[:3]}.{phone[3:6]}.{phone[6:]}"
            return formatted_phone
        else:
            print("Please enter a 10-digit phone number.")


def main():
    # Title / Greeting
    print("Account Validation Program")
    print()

    # Gather and validate inputs
    full_name = get_valid_full_name()
    password = get_valid_password()
    email = get_valid_email()
    phone = get_valid_phone()
    print()

    # Extract first name for confirmation message
    index = full_name.find(" ")
    first_name = full_name[:index]

    # Confirmation and Exit Message
    print(f"Hi {first_name}, thanks for creating an account.")
    print(f"We'll text your confirmation code to this number: {phone}")
    print("\nThank you for using the Account Validation Program. Goodbye!")


if __name__ == "__main__":
    main()