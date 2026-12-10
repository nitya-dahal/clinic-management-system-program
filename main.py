import file_utils as util
import patient as p
import receptionist as r
import doctor as d
import nurse as n

AVAILABLE_DOMAIN = ['gmail.com','hotmail.com']

def login():
    while True:
        print("------------------------------\n"
        "Clinic Management System\n"
        "------------------------------\n")

        #input email
        user_email = input("Please enter your email (leave blank to exit): ")

        #exit case
        if user_email == '':
            print("------------------------------\n"
                  "Exiting program\n"
                  "------------------------------\n")
            break

        #validate user email
        email_parts = user_email.strip().split('@')
        #check has only 1 @ and both sides are not empty
        if len(email_parts) != 2 or not email_parts[0] or not email_parts[1] :
            print("Invalid email format!")
            continue
        else:
            user_name, user_domain = email_parts
        #check if domain is a supported domain
        if user_domain not in AVAILABLE_DOMAIN:
            print("Domain is not supported!")
            continue

        #find user email in file and assign result as the found line
        result = util.search_in_file("user.txt", email = user_email)
        if not result:
            print("No email found")
            continue

        #assign line into variables for more readable code
        email, raw_password, user_id, user_role = result[0]

        #gives user 3 attempts to enter password
        attempt = 3

        while attempt > 0:
            #input password
            input_password = input("Please enter your password: ")

            #check password
            if input_password == raw_password:
                match user_role:
                    case 'patient':
                        p.patient_menu(user_id)
                    case 'receptionist':
                        r.receptionist_menu()
                    case 'doctor':
                        d.doctor_menu(user_id)
                    case 'nurse':
                        n.nurse_menu()
                    case _:
                        print("Error: Role is unidentified")
                break
            else:
                print("Wrong Password!")
                attempt -= 1
        else:
            print("Too many fails, please log in again.")

if __name__ == "__main__":
    login()



