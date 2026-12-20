# Bank Management System (Python)

> **Work in Progress:** This project is actively under development. Features, validation rules, error handling, data storage, and architecture are still evolving and will be improved over time.

A menu-driven command-line Bank Management System written in Python that stores account records locally in `accounts.json`.

## Current Features

- **Create Account:** Collects user details (`full_name`, `age`, `email`, `phone`, `initial_deposit`), validates age (18+) and 10-digit numeric phone numbers, generates a unique 10-digit account number, and saves the account to `accounts.json`.
- **Deposit Funds:** Looks up an account by account number, validates a positive deposit amount, updates `balance`, and saves changes to disk.
- **Withdraw Funds:** Checks for a positive balance and ensures the withdrawal amount does not exceed the current balance before deducting funds.
- **Update Account:** Lets an existing account holder update their email address or phone number.
- **Delete Account:** Prompts for confirmation (`Y`/`N`) before removing the account record from `accounts.json`.
- **Safe JSON Persistence:** Automatically initializes or recovers when `accounts.json` is missing, empty, or malformed.

## Project Structure

```text
.
├── bank_system.py   # CLI menu, input prompts, CRUD operations, and balance actions
├── accounts.json    # Local JSON storage (created automatically on first save)
└── README.md
```

## Getting Started

### Prerequisites

- Python 3.10+ (uses only the Python standard library: `json`, `random`, `pathlib`)

### Run the Application

```bash
python bank_system.py
```

### CLI Menu

1. Create Account
2. Deposit
3. Withdraw
4. Update Account
5. Delete Account
6. Exit

## Example Data Format (`accounts.json`)

```json
[
    {
        "full_name": "Aarav Sharma",
        "age": 24,
        "email": "aarav@example.com",
        "phone": "9876543210",
        "account_number": 4829104751,
        "balance": 5000
    }
]
```

## Known Limitations & Roadmap

Because this project is still a work in progress, upcoming fixes and improvements include:

- [ ] **Exit vs. Return in `withdraw_funds()`:** Replace `exit()` on overdraft with `return` so the CLI menu keeps running instead of terminating the program.
- [ ] **Validation & Missing-Account Feedback:** Use `prompt_int()` in `update_account()`, validate new phone numbers (10 digits) and non-empty emails, and print `"Account not found."` when `update_account()` or `delete_account()` finds no match.
- [ ] **Balance Inquiry & Account Lookup:** Add a read-only command to view account details and balance.
- [ ] **Transaction History:** Record timestamps and amounts for deposits and withdrawals.
- [ ] **Safer Storage:** Add atomic writes or migrate to SQLite.

## Notes

Feel free to fork, experiment, or contribute as the project evolves. Do not use this JSON-backed prototype for real financial data.