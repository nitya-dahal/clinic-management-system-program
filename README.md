# Clinic Management System (CMS)

A command-line Clinic Management System written in **pure Python** (no classes, no external libraries). It simulates a small clinic with four user roles, and stores all data in plain `.txt` files.

Built as a group assignment for **CT108-3-1-PYP (Programming with Python)**.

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

## Getting Started

**Requirements:** Python **3.10 or newer** (the login uses `match` / `case`). No extra packages needed.

```bash
git clone https://github.com/<your-username>/<your-repo-name>.git
cd <your-repo-name>
python main.py
```

Run it from inside the project folder, because the `.txt` files are read using relative paths.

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

## Assumptions and Limitations

- Passwords are stored in plain text, which is acceptable for a learning project but **not** for real systems
- Data lives in text files, so it is not suited to many simultaneous users
- Only `gmail.com` and `hotmail.com` email domains are accepted at login
- There is no admin role, accounts are created through the data files

## Possible Improvements

- Hash passwords
- Move storage to a database such as SQLite
- Add reports (daily appointments, revenue summary)
- Add appointment clash detection against doctor availability

## Team

| Name | TP Number | Contribution |
|------|-----------|--------------|
| _Your name_ | _TPxxxxxx_ | _e.g. Doctor module_ |
| _Member 2_ | _TPxxxxxx_ | _e.g. Receptionist module_ |
| _Member 3_ | _TPxxxxxx_ | _e.g. Nurse module_ |
| _Member 4_ | _TPxxxxxx_ | _e.g. Patient module_ |

## License

For educational purposes only.
