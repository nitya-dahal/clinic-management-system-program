import file_utils as utils

SEPARATOR = '|'

def view_appointments():
    print("\nDoctor's Appointment List")
    doctor_id = input("Enter Doctor ID (press Enter to view all): ").strip()
    if doctor_id:
        appointments = utils.search_in_file('appointments.txt', doctor_id=doctor_id)
    else:
        appointments = utils.search_in_file('appointments.txt')

    for appt in appointments:
        print(f"Patient ID: {appt[0]}, Doctor ID: {appt[1]}, Date: {appt[2]}, Time: {appt[3]}")

def record_observation():
    print("\nRecord Patient Observation ")
    pid = input("Enter Patient ID: ")
    bp = input("Enter Blood Pressure: ")
    pulse = input("Enter Pulse: ")
    temp = input("Enter Temperature: ")
    utils.append_file('observations.txt', pid, bp, pulse, temp)
    print(" Observation recorded successfully.")


def view_prescriptions():
    print("\nDoctor's Prescriptions")
    patient_id = input("Enter Patient ID to view prescriptions: ").strip()

    if not patient_id:
        print("Patient ID cannot be empty.")
        return

    prescriptions = utils.search_in_file('medical_record.txt', id=patient_id)

    if not prescriptions:
        print("No prescriptions found for this Patient ID.")
    else:
        for pre in prescriptions:
            print(f"Patient ID: {pre[0]}, diagnosis: {pre[1]}, prescriptions: {pre[2]}, treatment_plans: {pre[3]}")

def administer_medicine():
    print("\nAdminister Medicine ")
    pid = input("Enter Patient ID: ")
    med = input("Enter Medicine Name: ")
    utils.append_file('administer.txt', pid, med)
    print("✅ Medicine administration recorded.")

def nurse_menu():
    while True:
        print("\nPlease select an option:")
        print("1. View Doctor's Appointment List")
        print("2. Record Patient Observation")
        print("3. View Doctor's Prescriptions")
        print("4. Administer Medicine")
        print("5. Exit")
        choice = input("Enter choice (1-5): ")
        if choice == '1':
            view_appointments()
        elif choice == '2':
            record_observation()
        elif choice == '3':
            view_prescriptions()
        elif choice == '4':
            administer_medicine()
        elif choice == '5':
            print("Exiting program.")
            break
        else:
            print("Invalid choice, please try again.")