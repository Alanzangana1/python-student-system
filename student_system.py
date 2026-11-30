students = [
    {"name": "Anna Svensson", "email": "anna.svensson@example.com", "age": 30,  "student_id": 11230, "grades": {"Pythonprogrammering 1": 1, "Databasteknik": 4}},
    {"name": "Erik Lind", "email": "erik.lind@example.com", "age": 32,  "student_id": 11231, "grades": {"Pythonprogrammering 1": 1, "Pythonprogrammering 2": 3}},
    {"name": "Sara Holm", "age": 29,  "email": "sara.holm@example.com", "student_id": 11233, "grades": {"Pythonprogrammering 1": 1, "Affärsmannaskap": 2}},
    {"name": "Johan Berg", "age": 50,  "email": "johan.berg@example.com", "student_id": 11234, "grades": {"Pythonprogrammering 1": 1, "Webbramverk inom python": 5}},
]
def menu():
    while True:
        print("Welcome to the best student sytem in the world!")
        print("What whould you like to do")
        print("[q] To exit")
        print("[0] List all students")
        print("[1] Add a student")
        print("[2] Remove a student")

        choice = (input("Choose a option: "))
        if choice == "q":
            break
        elif choice == "0":
            list_all_student()
        elif choice == "1":
            add_student()
        elif choice == "2":
            remove_student()
        elif choice == "":
            print("You have to type something")
        else:
            print("Choose on of the options")

def list_all_student():
   while True:
    print("Choose a student with the number the student have")
    print("[q] to go back")
    for index, student in enumerate(students):
        print(f"[{index}] {student['name']} - ID: {student['student_id']}")
        print()

    choice = input("Enter your option: ")

    if choice.lower() == "q":
        break
    
    try:
        val = int(choice)
        if 0 <= val < len (students):
            student_menu(students[val])
        else:
            print("Number is not found in the list")
    except ValueError:
        print("You have to choose a number or q")
        

def student_menu(student):
    while True:
        print("[q] to go back")
        print("[0] to show summary of grades")
        print("[1] To list personalinformation ")
        
        choice = input()
        choice = choice.lower()

        if choice == "q":
            return
        elif choice == "0":
            print("Grades")
            for course, grade in student["grades"].items():
                print(f"{course}: {grade}")
        elif choice == "1":
            print("Listing personal information")
            print(f"Name: {student["name"]}")
            print(f"Id: {student["student_id"]}")
            print(f"Email: {student["email"]}")
            print(f"Age: {student["age"]}")
        else:
            print("Invalid option")        


def add_student():
    print("\nAdd a student")
    name = input("Name: ")
    email = input("Email: ")
    
    while True:
        try:
            age = int(input("Age: "))
            break
        except ValueError:
            print("Type a number please for age")

    while True:
        try:
            student_id = int(input("Student id: "))
            if len(str(student_id)) <= 10:
                break
            else:
                print("Student id cant be more then 10 numbers")
        except ValueError:
            print("Type a number please for student id")

        
    grades = {} 
    while True:
        add_course = input("Do you want to add a course? Yes or No: ").lower()
        if add_course == "yes":
            course = input("Add a course: ")
            while True:
                try:
                    grade = int(input("Grade only 1-5: "))
                    if 1 <= grade <=5:
                        break
                    else:
                        print("The grade has to be 1-5")
                except ValueError:
                    print("You have to type a number between 1-5")
                grades[course] = grade        
                print(f"{course} has been adden")
        elif add_course == "no":
                break
        else:
            print("Type yes or no")
                        
    new_student = {
        "name": name, 
        "email": email, 
        "age": age,
        "student_id": student_id,
        "grades": grades
        }

   
    students.append(new_student)
    print(f"{name} has been added")
    
def remove_student():
    print("Choose a student you want to remove: ")
    print("Type q to go bakck")
    
    for index, student in enumerate(students):
        print(f"[{index}], {student["name"]} - id: {student["student_id"]}")

    choice = input("Type a number of the student you want to remove or q to return: ")

    if choice.lower() == "q":
        return

    indexes = [str(i) for i in range(len(students))]

    if choice in indexes:
        index = int(choice) 
        removed = students.pop(index)  
        print(f"{removed['name']} have been removed")
    else:
        print("invalid number")
    
if __name__ == "__main__":
    menu()
   



    
