# Clinic Management System

This project is a command-line Clinic Management System written in **pure Python** (no classes, no external libraries). It simulates a small clinic with four user roles, and stores all data in plain `.txt` files.

## Features

| Role | What they can do |
|------|------------------|
| **Receptionist** | Register new patients, update patient details, schedule appointments, process payments |
| **Doctor** | View own appointments, view patient medical records, update diagnosis / prescriptions / treatment plans, block and unblock availability |
| **Nurse** | View doctor appointments, record patient observations (blood pressure, pulse, temperature), view prescriptions, record medicine administered |
| **Patient** | View own medical record (diagnosis, prescription), view upcoming appointments, update address and contact number, view payment history |

Other highlights:

- Email + password login with 3 attempts, and an allowed-email-domain check
- Role-based menus, so each role only sees its own functions
- Input validation (dates, IDs, email format, etc.) with re-prompting
- `try / except` around file operations with friendly error messages
- Reusable file helpers (`append_file`, `search_in_file`, `update_file`) that behave a bit like simple SELECT / UPDATE statements

## Project Structure

```
.
├── main.py             # Entry point: login and role routing
├── file_utils.py       # Shared file read / append / update helpers
├── receptionist.py     # Receptionist menu and functions
├── doctor.py           # Doctor menu and functions
├── nurse.py            # Nurse menu and functions
├── patient.py          # Patient menu and functions
│
├── user.txt            # Login accounts (email, password, id, role)
├── patient.txt         # Patient details
├── doctor.txt          # Doctor details
├── appointments.txt    # Scheduled appointments
├── availability.txt    # Doctor blocked dates / times
├── medical_record.txt  # Diagnosis, prescriptions, treatment plans
├── observations.txt    # Nurse observations (BP, pulse, temperature)
├── administer.txt      # Medicine administered to patients
└── payment.txt         # Billing and payment records
```

## Data Format

Every `.txt` file uses a header row followed by `|`-separated records, for example:

```
id|name|DOB|gender|contact|address|medical_history
P001|Emily Brooks|12-04-1990|female|011-23456789|...|Asthma, Seasonal Allergies
```

- Patient IDs look like `P001`, doctor IDs like `D001`, payments like `PAY001`
- Dates use `DD-MM-YYYY`, times use `HH:MM`

## Sample Login (Test Data)

The included `.txt` files contain **fictional test data only**. You can log in with accounts from `user.txt`, one per role:

| Role | Where to find the account |
|------|---------------------------|
| Patient | any `patient` row in `user.txt` |
| Doctor | any `doctor` row in `user.txt` |
| Nurse | any `nurse` row in `user.txt` |
| Receptionist | the `receptionist` row in `user.txt` |

Leave the email blank at the login prompt to exit the program.

## Screenshots

<!-- Add screenshots here, e.g. -->
<!-- ![Login](screenshots/login.png) -->
<!-- ![Receptionist menu](screenshots/receptionist-menu.png) -->

## License

For educational purposes only.
