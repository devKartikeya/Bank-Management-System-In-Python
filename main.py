import json
import random
from pathlib import Path
from utilities import is_valid_email, is_valid_phone, generate_account_number

DATA_FILE = Path("accounts.json")

def load_accounts() -> list[dict]:
    if not DATA_FILE.exists():
        return []
    try:
        with DATA_FILE.open("r", encoding="utf-8") as file:
            data = json.load(file)
            return data if isinstance(data, list) else []
    except json.JSONDecodeError:
        return []

def save_accounts(accounts: list[dict]) -> None:
    with DATA_FILE.open("w", encoding="utf-8") as file:
        json.dump(accounts, file, indent=4)

def prompt_int(prompt: str, min_value: int | None = None) -> int:
    while True:
        raw = input(prompt).strip()
        try:
            value = int(raw)
        except ValueError:
            print("Please enter a valid whole number.")
            continue
        if min_value is not None and value < min_value:
            print(f"Value must be at least {min_value}.")
            continue
        return value

def list_all_accounts():
    accounts = load_accounts()
    print(accounts)
          
admin_options = {
    "1": ("Lists all accounts", list_all_accounts)
}

def check_admin():
    admin = input("Enter Admin Password").strip()
    with open(".env", "r") as file:
        content = file.read()
        admin_passwod = content.split("=")
        if (admin == admin_passwod[1].strip()):
            print(f"Welcome {admin}")
            
            for key, (label, _) in admin_options.items():
                        print(f"{key}. {label}")
            
            choice = input("Choose an option: ").strip()
            
            action = admin_options.get(choice)
            _, handler = action
            handler()
           
        else: 
            print("Do not try to enter the system")
            exit()

def build_account_record(
    full_name: str,
    age: int,
    email: str,
    phone: str,
    account_number: int,
    balance: int,
) -> dict:
    return {
        "full_name": full_name,
        "age": age,
        "email": email,
        "phone": phone,
        "account_number": account_number,
        "balance": balance,
    }

def create_account() -> None:
    full_name = input("Enter your Full Name: ").strip()
    if not full_name:
        print("Full name cannot be empty.")
        return

    age = prompt_int("Enter your age: ")
    if age < 18:
        print("Sorry, age must be greater than 18!")
        return

    email = input("Enter your Email: ").strip()
    if not is_valid_email(email):
        print("Sorry, please enter a valid email address!")
        return

    phone = input("Enter your Phone Number: ").strip()
    if not is_valid_phone(phone):
        print("Sorry, Phone Number must be 10 digits!")
        return

    initial_deposit = prompt_int("Enter initial deposit amount: ", min_value=0)

    accounts = load_accounts()
    existing_numbers = {acc["account_number"] for acc in accounts}
    account_number = generate_account_number(existing_numbers)

    account = build_account_record(
        full_name=full_name,
        age=age,
        email=email,
        phone=phone,
        account_number=account_number,
        balance=initial_deposit,
    )
    accounts.append(account)
    save_accounts(accounts)

    print("\nCongratulations! Your account has been successfully created.")
    print(
        f"Full name: {full_name}\n"
        f"Age: {age}\n"
        f"Email: {email}\n"
        f"Phone: {phone}\n"
        f"Account number: {account_number}\n"
        f"Balance: {initial_deposit}"
    )

def deposit_funds() -> None:
    account_number = prompt_int("Enter your account number: ")
    accounts = load_accounts()

    for account in accounts:
        if account["account_number"] == account_number:
            amount = prompt_int("Enter amount to be deposited: ", min_value=1)
            account["balance"] += amount
            save_accounts(accounts)
            print(f"Deposit successful. Your new balance is: {account['balance']}")
            return

    print("Account not found.")

def withdraw_funds() -> None:
    account_number = prompt_int("Enter your account number: ")
    accounts = load_accounts()

    for account in accounts:
        if account["account_number"] == account_number:
            if account["balance"] <= 0:
                print("Insufficient balance to withdraw.")
                return

            amount = prompt_int("Enter amount to be withdrawn: ", min_value=1)
            if amount > account["balance"]:
                print("Withdraw amount cannot be more than current balance!")
                return

            account["balance"] -= amount
            save_accounts(accounts)
            print(f"Withdraw successful. Your current balance is: {account['balance']}")
            return

    print("Account not found.")

def update_account() -> None:
    account_number = prompt_int("Enter your account number: ")
    accounts = load_accounts()

    for account in accounts:
        if account["account_number"] == account_number:
            print("1. Edit email")
            print("2. Edit phone number")
            choice = prompt_int("Enter your choice (1 or 2): ")

            if choice == 1:
                email = input("Enter new Email: ").strip()
                if not is_valid_email(email):
                    print("Invalid email address!")
                    return
                account["email"] = email
                save_accounts(accounts)
                print("Your account has been successfully updated!")
            elif choice == 2:
                phone = input("Enter new Phone number: ").strip()
                if not is_valid_phone(phone):
                    print("Phone Number must be 10 digits!")
                    return
                account["phone"] = phone
                save_accounts(accounts)
                print("Your account has been successfully updated!")
            else:
                print("Invalid choice!")
            return

    print("Account not found.")

def delete_account() -> None:
    account_number = prompt_int("Enter your account number: ")
    accounts = load_accounts()

    for account in accounts:
        if account["account_number"] == account_number:
            choice = (
                input(
                    'Are you sure to delete your account?\nPress "Y" to DELETE and "N" to CANCEL: '
                )
                .strip()
                .lower()
            )
            if choice == "y":
                accounts.remove(account)
                save_accounts(accounts)
                print("Your account has been successfully deleted!")
            elif choice == "n":
                print("Account deletion cancelled!")
            else:
                print("Invalid choice!")
            return

    print("Account not found.")

def main() -> None:
    actions = {
        "1": ("Create Account", create_account),
        "2": ("Deposit", deposit_funds),
        "3": ("Withdraw", withdraw_funds),
        "4": ("Update Account", update_account),
        "5": ("Delete Account", delete_account),
        "6": ("Exit", None),
        "7": ("Admin Login", check_admin),
    }

    while True:
        print("\n--- Bank Management System ---")
        for key, (label, _) in actions.items():
            print(f"{key}. {label}")

        choice = input("Choose an option: ").strip()
        if choice == "6":
            print("Goodbye.")
            break

        action = actions.get(choice)
        if action is None:
            print("Invalid option.")
            continue

        _, handler = action
        handler()


if __name__ == "__main__":
    main()