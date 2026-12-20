import json
import random
from pathlib import Path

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


def generate_account_number(existing_numbers: set[int]) -> int:
    while True:
        number = random.randint(1000000000, 9999999999)
        if number not in existing_numbers:
            return number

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
    phone = input("Enter your Phone Number: ").strip()
    if not (phone.isdigit() and len(phone) == 10):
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
                exit()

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
            choice = int(input("Enter 1 to edit email and 2 to edit phone number: "))
            
            if choice == 1:
                email = input("Enter new Email: ")
                account["email"] = email
                save_accounts(accounts)
                print("Your account has been successfully updated !")
                
            elif choice == 2:
                phone = input("Enter new Phone number: ")
                account["phone"] = phone
                save_accounts(accounts)
                print("Your account has been successfully updated !")
                
            else:
                print("Invalid choice !")
                return

def main() -> None:
    actions = {
        "1": ("Create Account", create_account),
        "2": ("Deposit", deposit_funds),
        "3": ("Withdraw", withdraw_funds),
        "4": ("Update Account", update_account),
        "5": ("Exit", None),
    }

    while True:
        print("\n--- Bank Management System ---")
        for key, (label, _) in actions.items():
            print(f"{key}. {label}")

        choice = input("Choose an option: ").strip()
        if choice == "5":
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