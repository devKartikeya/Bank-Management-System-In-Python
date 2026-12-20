# Bank Management System (Python)

> **Work in Progress:** This project is actively under development. Features, validation rules, data storage, and architecture are still evolving and will be improved over time.

A lightweight command-line Bank Management System written in Python that stores account records locally in a JSON file (`accounts.json`).

## Current Features

- **Create Account:** Collects basic user details (`full_name`, `age`, `email`, `phone`, `initial_deposit`), validates age (18+) and 10-digit phone numbers, generates a unique 10-digit account number, and saves the record to `accounts.json`.
- **Deposit Funds:** Looks up an account by account number, validates a positive deposit amount, updates the balance in place, and persists changes to disk.
- **Safe JSON Persistence:** Automatically initializes or recovers when `accounts.json` is missing, empty, or malformed.

## Project Structure

```text
.
├── bank_system.py   # CLI entry point, validation, and account operations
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

## Roadmap & Planned Improvements

Because this project is still a work in progress, upcoming updates include:

- [ ] Withdrawals with overdraft protection and daily limits
- [ ] Balance inquiry and account lookup commands
- [ ] Stronger email/phone validation and duplicate-account checks
- [ ] Transaction history logs (timestamps, deposit/withdrawal entries)
- [ ] Refactoring into `BankAccount` and `Bank` classes with unit tests
- [ ] Atomic file writes (or SQLite migration) to prevent corruption during concurrent edits

## Contributing / Notes

Feel free to fork, experiment, or suggest improvements as the CLI evolves. Avoid using this JSON-backed prototype for real financial data.