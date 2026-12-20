import random

def is_valid_phone(phone: str) -> bool:
    return phone.isdigit() and len(phone) == 10

def is_valid_email(email: str) -> bool:
    return "@" in email and "." in email.split("@")[-1] and " " not in email

def generate_account_number(existing_numbers: set[int]) -> int:
    while True:
        number = random.randint(1000000000, 9999999999)
        if number not in existing_numbers:
            return number