students = {}
logged_user = ''
logged = False

def register():
    print("\n--- Student Registration ---")
    username = input("Enter Username (unique): ")
    if username in students:
        print("Username already exists!\n")
        return
    
    password = input("Enter Password: ")
    name = input("Enter Full Name: ")
    age = input("Enter Age: ")
    gender = input("Enter Gender: ")
    email = input("Enter Email: ")
    phone = input("Enter Phone Number: ")
    course = input("Enter Course Enrolled: ")
    branch = input("Enter Branch/Department: ")
    year = input("Enter Year of Study: ")
    address = input("Enter Address: ")

    students[username] = {
        "password": password,
        "name": name,
        "age": age,
        "gender": gender,
        "email": email,
        "phone": phone,
        "course": course,
        "branch": branch,
        "year": year,
        "address": address
    }
    print("Registration Successful!\n")

def login():
    global logged_user, logged
    print("\n--- Login ---")
    username = input("Enter Username: ")
    password = input("Enter Password: ")

    if username in students and students[username]["password"] == password:
        logged = True
        logged_user = username
        print(f"Welcome {students[username]['name']}! You are now logged in.\n")
    else:
        print("Invalid Username or Password!\n")

def show_profile():
    global logged_user, logged
    if not logged:
        print("Please login first!\n")
        return
    
    print("\n--- Student Profile ---")
    profile = students[logged_user]
    for key, value in profile.items():
        if key != "password":
            print(f"{key.capitalize()}: {value}")
    print()

def update_profile():
    global logged_user, logged
    if not logged:
        print("Please login first!\n")
        return
    
    print("\n--- Update Profile ---")
    print("Options: name, age, gender, email, phone, course, branch, year, address")
    field = input("Enter field name: ").lower()

    if field in students[logged_user] and field != "password":
        new_value = input(f"Enter new {field}: ")
        students[logged_user][field] = new_value
        print(f"{field.capitalize()} updated successfully!\n")
    else:
        print("Invalid field!\n")

def logout():
    global logged_user, logged
    if logged:
        print(f"User {logged_user} logged out successfully!\n")
        logged_user = ''
        logged = False
    else:
        print("No user is currently logged in!\n")

def terminate():
    print("Exiting the program.")
    exit()

def main():
    while True:
        print("Welcome in LNCT Student System")
        response = input(''' 
1. Registration
2. Login
3. Profile
4. Update profile
5. Logout
6. Main Menu
7. Exit

Select option: ''')

        if response == '1':
            register()
        elif response == '2':
            login()
        elif response == '3':
            show_profile()
        elif response == '4':
            update_profile()
        elif response == '5':
            logout()
        elif response == '6':
            continue
        elif response == '7':
            terminate()
        else:
            print("Invalid Choice\n")

main()
