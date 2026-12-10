# Doctor Role Functions for Clinic Management System
# This file contains all functionalities accessible to doctors including:
# - Viewing appointments
# - Viewing and updating patient medical records
# - Adding and removing availability
# - All data is stored and managed using external text files

import file_utils as utils

#Doctor menu
#Allows doctor to choose from available features and use the related functions
def doctor_menu(doctor_id):
    while True:
        #Show the main menu content
        print("""
===========================
       DOCTOR MENU
===========================
1. View Appointments
2. View Patient Medical Records
3. Update Patient Medical Records
4. Add Availability
5. Remove Availability
6. Exit
""")
        choice = input("Enter your choice (1-6): ").strip()

        #use the function based on selected option
        if choice == '1':
            doctor_view_appointments(doctor_id)
        elif choice == '2':
            doctor_view_medical_record(doctor_id)
        elif choice == '3':
            doctor_update_medical_records(doctor_id)
        elif choice == '4':
            doctor_manage_availability(doctor_id)
        elif choice == '5':
            doctor_remove_availability(doctor_id)
        elif choice == '6':
            print("Logging out...")
            break
        else:
            #If the request is invalid show this message
            print("Invalid choice. Please enter 1 to 6.")


#Doctor view appointments
# Reads from appointments.txt and filters by doctor_id
def doctor_view_appointments(doctor_id):
    # Get appointments for a specific doctor
    appointments = utils.search_in_file("appointments.txt", doctor_id=doctor_id)

    # If that specific doctor doesn't have any appointments show a message and return
    if not appointments:
        print('There is not any appointment.')
        return
    #showing appointments for the specific doctor
    print("Upcoming appointments:")
    for appointment in appointments:
        patient_id, doctor_id, date, time = appointment
        # Print the message for the appointments
        print(f'Patient {patient_id} at {time} on {date}')


# Doctor view medical history
# Asks for patient ID and reads from medical_record.txt
def doctor_view_medical_record(doctor_id):
    patient_id = input("Please enter the patient ID that you are looking for: ").strip().upper()
    medical_records = utils.search_in_file("medical_record.txt", id=patient_id)
    #If there is not any record show this message
    if not medical_records:
        print("There is not any medical record for this patient.")
        return
    #Display all existing records
    print('Medical records:')
    for record in medical_records:
        patient_id,diagnosis, prescriptions, treatment_plans = record

        print(f'''
Diagnosis: {diagnosis}
prescriptions: {prescriptions}
Treatment plan: {treatment_plans}
''')


# Doctor updates patients records
# Uses update_file from file_utils to modify medical_record.txt
def doctor_update_medical_records(doctor_id):
    # Ask for the patient ID to update
    patient_id = input("Please enter the patient ID to update the medical records: ")
    medical_records = utils.search_in_file("medical_record.txt", id=patient_id)

    if not medical_records:
        print("There is not any medical records.")
        return

    # Display the options for what the doctor can update
    print('''
What do you want to do?
1. Diagnosis
2. Prescriptions
3. Treatment plans
    ''')
    choice = input('Please enter your choice (1, 2, or 3): ')

    # Based on the choice, ask for new input and set the correct field name
    if choice == '1':
        update = input("Enter the new diagnosis: ")
        update_field = 'diagnosis'
    elif choice == '2':
        update = input("Enter the new prescription: ")
        update_field = 'prescriptions'
    elif choice == '3':
        update = input("Enter the new treatment plan:")
        update_field = 'treatment_plans'
    else:
        print("Invalid request!")
        return

    # Update the file using the utility function
    utils.update_file(
        file_name='medical_record.txt',
        update_data={ update_field : update },
        target_data={ 'id' : patient_id}
    )
    print(f'{update_field} updated successfully for patient {patient_id}.')


# Doctor manage availability

def doctor_manage_availability(doctor_id):
    # Ask for available date and time to add to the availability file
    available_date = input("Please enter your available date: ")
    available_time = input("Please enter your available time: ")

    # Add this info to 'availability.txt'
    utils.append_file("availability.txt", doctor_id, available_date, available_time)
    print("You saved the availability successfully.")

#doctor manage availability
def doctor_remove_availability(doctor_id):
    #Search for all availability slots for this doctor
    availability_list = utils.search_in_file("availability.txt", doctor_id=doctor_id)

    if not availability_list:
        print("You have no availability to remove.")
        return

    #Show a numbered list of current availability slots
    print("\nYour current availability:")
    for i, record in enumerate(availability_list, start=1):
        _, date, time = record
        print(f"{i}. {date} at {time}")

    try:
        choice = int(input("Enter the number of the availability to remove (0 to cancel): "))
        if choice == 0:
            print("Canceling removal.")
            return
        if choice < 1 or choice > len(availability_list):
            print("Invalid choice.")
            return
    except ValueError:
        print("Please enter a valid number.")
        return

    #Remove the selected line from availability.txt
    line_to_remove = availability_list[choice - 1]

    try:
        with open("availability.txt", "r") as file:
            lines = file.readlines()

        with open("availability.txt", "w") as file:
            for line in lines:
                #Skip the line that needs to be removed
                if "|".join(line_to_remove) not in line:
                    file.write(line)

        print(f"Removed availability on {line_to_remove[1]} at {line_to_remove[2]}.")
    except FileNotFoundError:
        print("Availability file not found.")