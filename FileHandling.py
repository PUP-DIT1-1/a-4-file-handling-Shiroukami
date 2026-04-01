def get_stud(names, grades):
    numstud = int(input("How many student/s you want to add?: "))
    for i in range(numstud):
        name = input("Enter Name: ")
        names.append(name)

        student_grades = []
        for j in range(3):
            if j == 0:
                sub = "Math"
            elif j == 1:
                sub = "English"
            elif j == 2:
                sub = "Science"    
            grade = float(input("Enter " + sub + " Grade: " ))
            student_grades.append(grade)
        
        grades.append(student_grades)
        print()
    save_stud(names,grades)    

def save_stud(names,grades):
    with open("Student.txt", "w") as file:
        for i in range(len(names)):
            line = names[i]

            for j in grades[i]:
                line += "," + str(j)

            file.write(line + "\n")

def load_stud():
    names =[]
    grades = []

    try:
        with open("Student.txt", "r") as file:
            for line in file:
                parts = line.strip().split(",")

                names.append(parts[0])

                student_grades = []
                for j in parts [1:]:
                    student_grades.append(float(j))
                grades.append(student_grades)
    except FileNotFoundError:
        pass

    return names, grades           

def view_records(names,grades):
    if len(names) == 0:
        print("No Data Yet!")
        return
    
    for i in range(len(names)):
        print("Name: ",names[i], "|", end = " ")

        for j in grades[i]:
            print(j, "|", end =" ")

        avg = sum(grades[i]) / len(grades[i])
        print(f"Avg: {avg:.1f}")

def delete_stud(names,grades):
    if len(names) == 0:
        print("No Data Yet!")
        return
    while True:
        target = input("Enter Student Name to Delete(Type 'Stop' to finish): ")

        if target.lower() == "stop":
            break

        elif target in names:
            index = names.index(target)

            names.pop(index)
            grades.pop(index)

            save_stud(names,grades)    
            
            print("The Student Record has been Successfully Deleted")
        else:
            print("Student Not Found") 

def edit_stud(names,grades):
    if len(names) == 0:
        print("No Data Yet!")
        return
    while True:
        target = input("Enter Student Name to Edit(Type 'Stop' to finish): ")

        if target.lower() == "stop":
            break;   

        elif target in names:
            index = names.index(target)

            print("Current grades: ", grades[index])

            subjects = ["Math", "English", "Science"]
            new_grades = []
            for sub in subjects:
                grade = float(input(f"Enter new {sub} grade: "))
                new_grades.append(grade)
            
            grades[index] = new_grades

            save_stud(names,grades)
        else:
            print("Student Not Found")
    
def main():

    names, grades = load_stud()
    run = True

    while run:
        print("""
==== Student Record ====
1. Add Students
2. View Student Record
3. Edit Student Record
4. Delete Student Record
5. Exit
""")
    
        option = int(input("Option: "))

        if option == 1:
            get_stud(names,grades)
        elif option == 2:
            view_records(names,grades)
    
        elif option == 3:
            edit_stud(names,grades)

        elif option == 4:
            delete_stud(names,grades)

        elif option == 5:
            print("Thank you For Using The Student Record!")
            run = False

main()