from datetime import datetime

APPOINTMENTS_FILE = "appointments.txt"
DOCTOR_FILE = 'doctor.txt'
PATIENTS_FILE = "patient.txt"
PAYMENTS_FILE = "payment.txt"

#menu for receptionist
def receptionist_menu():
    while True:
        print("\n--- Receptionist Menu ---")
        print("1. Register New Patient")
        print("2. Update Patient Details")
        print("3. Schedule Appointment")
        print("4. Process Payment")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            register_patient()
        elif choice == '2':
            update_patient()
        elif choice == '3':
            schedule_appointment()
        elif choice == '4':
            process_payment()
        elif choice == '5':
            print("Exiting Receptionist Menu.")
            break
        else:
            print("Invalid choice. Please try again.")

#function to register a new patient
def register_patient():
    print("\n--- Register New Patient ---")

    #checking if patient id already exists
    with open(PATIENTS_FILE, "r") as f:
        data = f.read()

    while True:
        patient_id = input("Enter patient ID: ")

        if patient_id in data:
            print("ID already exists. Please enter a new ID.")
        else:
            break  #the loop is exited if id already exists

    #validation for name to have alphabets only and no empty input
    while True:
        name = input("Enter Full Name: ").strip()
        if all(word.isalpha() for word in name.split()):
            if name != '':
                break
        else:
            print("Invalid input. Please Enter Again.")


    while True:
        dob = input("Enter Date of Birth (DD-MM-YYYY): ").strip()
        try:
            # validation for dob where date cannot be in the future
            dob_date = datetime.strptime(dob, "%d-%m-%Y")
            if dob_date > datetime.today():
                print('DOB cannot be in the future.')
            else:

                break
        except ValueError:
            print("Invalid date format. Please use DD-MM-YYYY.")


    while True:
         gender = input("Enter Gender: ").strip().capitalize()
         if gender in ["Male", "Female"]:
            break
         else:
            print("Invalid input. Please enter either 'Male' or 'Female'.")


    while True:
        contact = input("Enter Contact Number (Format: xxx-xxxxxxxx): ").strip()
        if len(contact) == 12 and contact[3] == "-" and contact[:3].isdigit() and contact[4:].isdigit():
            break
        else:
            print("Invalid format. Use xxx-xxxxxxxx (e.g., 012-34567890)")

    while True:
        address = input("Enter Address: ").strip()
        if address:
            break
        else:
            print("Address cannot be empty.")


    medical_history = input ("Medical History: ")

    with open(PATIENTS_FILE, "a") as f:
        #to save patient record
        f.write(f"{patient_id}|{name}|{dob}|{gender}|{contact}|{address}|{medical_history}\n")
    print("Patient registered successfully.")


# function for updating existing patient details
def update_patient():
    print("\n--- Update Patient Details ---")

    while True:
        user_id = input("Enter Patient ID to update: ").strip()
        try:
            with open(PATIENTS_FILE, "r") as f:
                lines = f.readlines()
        except FileNotFoundError:
            print("Patient file not found.")
            return

        #checking if user_id exists in the file
        if any(user_id == line.strip().split('|')[0] for line in lines):
            break
        else:
            print("Patient ID not found. Please try again.")

    updated_lines = []
    found = False

    for line in lines:
        data = line.strip().split("|")
        if data[0] == user_id:
            found = True
            print(f"\nCurrent Data:\n{line.strip()}")
            print("\nWhat do you want to update?")
            print("1. Name")
            print("2. Date of Birth")
            print("3. Gender")
            print("4. Contact")
            print("5. Address")
            print("6. Medical History")
            print("7. Cancel")

            choice = input("Enter choice (1-7): ").strip()

            if choice == "1":
                data[1] = input("Enter new Name: ").strip()
            elif choice == "2":
                while True:
                    dob = input("Enter new Date of Birth (DD-MM-YYYY): ").strip()
                    try:
                        dob_date = datetime.strptime(dob, "%d-%m-%Y")
                        if dob_date > datetime.today():
                            print("DOB cannot be in the future.")
                        else:
                            data[2] = dob
                            break
                    except ValueError:
                        print("Invalid date format.")
            elif choice == "3":
                while True:
                    gender = input("Enter new Gender (Male/Female): ").strip().capitalize()
                    if gender in ["Male", "Female"]:
                        data[3] = gender
                        break
                    else:
                        print("Invalid input.")
            elif choice == "4":
                data[4] = input("Enter new Contact Number: ").strip()
            elif choice == "5":
                data[5] = input("Enter new Address: ").strip()
            elif choice == "6":
                data[6] = input("Enter new Medical History: ").strip()
            elif choice == "7":
                print("Update cancelled.")
                updated_lines.append("|".join(data) + "\n")
                continue
            else:
                print("Invalid choice. No update performed.")
            updated_lines.append("|".join(data) + "\n")
        else:
            updated_lines.append(line)

    if found:
        with open(PATIENTS_FILE, "w") as f:
            f.writelines(updated_lines)
        print("Patient details updated successfully.")
    else:
        print("Patient ID not found.")


#function to schedule appointment
def schedule_appointment():
    print("\n--- Schedule Appointment ---")

    while True:
        user_id = input("Enter patient ID: ").strip()
        if any(user_id == line.strip().split('|')[0] for line in open(PATIENTS_FILE)): break
        print("Patient ID not found. Try again.")

    while True:
        doctor_id = input("Enter doctor ID: ").strip()
        if any(doctor_id == line.strip().split('|')[0] for line in open(DOCTOR_FILE)): break
        print("Doctor ID not found. Try again.")

    while True:
        date = input("Enter Appointment Date (YYYY-MM-DD): ").strip()
        try:
            datetime.strptime(date, "%Y-%m-%d"); break
        except:
            print("Invalid date format.")

    while True:
        time = input("Enter Appointment Time (HH:MM): ").strip()
        try:
            datetime.strptime(time, "%H:%M"); break
        except:
            print("Invalid time format.")
    with open(APPOINTMENTS_FILE, "a") as f:
        f.write(f"{user_id}|{doctor_id}|{date}|{time}\n")

    print("Appointment scheduled.")


# function to process payment and generate receipt
def process_payment():
    print("\n--- Processing Payment ---")

    while True:
        p_id = input("Enter Payment ID (e.g. PAY001): ").strip().upper()
        found = False
        if p_id.startswith("PAY") and len(p_id) == 6 and p_id[3:].isdigit():
            try:
                with open(PAYMENTS_FILE) as f:
                    for line in f:
                        if p_id == line.strip().split("|")[0]: found = True; break
            except:
                pass
            if not found: break
            print("ID already exists.")
        else:
            print("Invalid format.")

    while True:
        amt = input("Enter Payment Amount (RM): ").strip()
        try:
            amount = float(amt)
            if amount > 0:
                break
            else:
                print("Amount Invalid. Enter again.")
        except:
            print("Invalid input. Please enter a number.")

        # Validate patient ID
    try:
        valid_ids = {line.split("|")[0] for line in open(PATIENTS_FILE)}
    except:
        print("patients.txt not found.");
        return

    while True:
        patient_id = input("Enter patient ID: ").strip()
        if patient_id in valid_ids:
            break
        print("Invalid patient ID.")

    while True:
        status = input("Enter payment status (paid/pending): ").strip().lower()
        if status in ["paid", "pending"]:
            break
        print("Enter 'paid' or 'pending' only.")

    # get date only if payment is made
    if status == "paid":
        while True:
            date = input("Enter Payment Date (YYYY-MM-DD): ").strip()
            try:
                datetime.strptime(date, "%Y-%m-%d");
                break
            except:
                print("Invalid date format.")
    else:
        date = '' #no payment date for pending status
        with open(PAYMENTS_FILE, "a") as f:
            f.write(f"{p_id}|{amount:.2f}|{patient_id}|{status}|{date}\n")

    #receipt
    print("\n--- Payment Receipt ---")
    print("Payment ID:", p_id)
    print("Patient ID:", patient_id)
    print("Amount: RM", f"{amount:.2f}")
    print("Status:", status.capitalize())
    if date: print("Date:", date)