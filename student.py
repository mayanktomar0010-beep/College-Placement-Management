import csv
import os

class Student:
    File_Name = "students_info.csv"

    def __init__(self, roll_no=0, name="", branch="", email="", cgpa=0.0, skills=""):
        self.roll_no = roll_no
        self.name = name
        self.branch = branch
        self.email = email
        self.cgpa = cgpa
        self.skills = skills
        self.status = "Not Placed"

    @staticmethod
    def create_file():
        if not os.path.exists(Student.File_Name):
            with open(Student.File_Name, "w", newline="") as f:
                writer = csv.writer(f)

                writer.writerow([
                    "Roll-No",
                    "Name", 
                    "Branch",
                    "Email",
                    "CGPA",
                    "Skills",
                    "Status"
                ])

    def add_student(self):
        Student.create_file()
        print()
        print("--- Add Student ---")
        print()
        while True:
            try:
                print()
                self.roll_no = int(input("Enter Roll-No: "))
                break
            except ValueError:
                print("Enter Roll-No in Digits !")
        

        with open(Student.File_Name, "r") as f:
            reader = csv.reader(f)

            next(reader,None)

            for row in reader:
                if int(row[0]) == self.roll_no:
                    print()
                    print("--- Student Already Exists ---")
                    return
        while True: 
            self.name = input("Enter Name: ").title()
            if self.name.replace(" ", "").isalpha():
                break
            else:
                print()
                print("Enter a Valid Name !")
                print()
        
        while True:
            self.branch = input("Enter Branch: ").upper()
            if self.branch.replace(" ","").isalpha():
                break
            else:
                print()
                print("Enter a Valid Branch !")
                print()

        while True:
            self.email = input("Enter Email: ")
            alphabets = any(char.isalpha() for char in self.email)
            if "@" in self.email and "." in self.email and alphabets:
                break
            else:
                print()
                print("Enter a Valid Email !")
                print()

        while True:
            try:
                self.cgpa = float(input("Enter CGPA: "))
                if self.cgpa >= 0.0 and self.cgpa <= 10.0:
                    break
                else:
                    print("CGPA must be between 0-10")
            except ValueError:
                print()
                print("Enter a Decimal Value")
                print()
        while True:
            self.skills = input("Enter Skills: ").title()
            if self.skills.replace(" ", "").isalpha():
                break
            else:
                print()
                print("Enter a Valid Skill !")
                print()

        with open(Student.File_Name, "a", newline="") as f:
            writer = csv.writer(f)

            writer.writerow([
                self.roll_no,
                self.name,
                self.branch,
                self.email,
                self.cgpa,
                self.skills,
                self.status
            ])
        
        print("\n--- Student Added Successfully ---")
    
    def view_student(self):
        self.create_file()
        print()
        print("--- Displaying Students ---")
        with open(Student.File_Name, "r") as f:
            reader = csv.reader(f)

            next(reader,None)

            found = False

            for row in reader:
                found = True
                print("\n")
                print("------------------")
                print("Roll   :", row[0])
                print("Name   :", row[1])
                print("Branch :", row[2])
                print("Email  :", row[3])
                print("CGPA   :", row[4])
                print("Skills :", row[5])
                print("Status :", row[6])
                print("------------------")
            
            if not found:
                print("\n--- No Student Found ---")
    
    def search_student(self):
        print()
        print("--- Search Student ---")
        print()
        while True:
            try:
                print()
                roll = int(input("Enter Roll-No: "))
                break
            except ValueError:
                print("Enter Roll-No in Digits !")

        with open(Student.File_Name, "r") as f:
            reader = csv.reader(f)

            next(reader,None)

            for row in reader:
                if roll == int(row[0]):
                    print()
                    print("--- Student Found ---")
                    print()
                    print("------------------")
                    print("Roll :", row[0])
                    print("Name :", row[1])
                    print("Branch :", row[2])
                    print("Email :", row[3])
                    print("CGPA :", row[4])
                    print("Skills :", row[5])
                    print("Status :", row[6])
                    print("------------------")
                    return
        
        print("\n--- Student Not Found ---")

    def delete_student(self):
        print()
        print("--- Delete Student ---")
        while True:
            try:
                print()
                roll = int(input("Enter Roll-No: "))
                break
            except ValueError:
                print("Enter Roll-No in Digits !")

        rows = []

        found = False

        with open(Student.File_Name, "r") as f:
            reader = csv.reader(f)

            header = next(reader,None)

            for row in reader:
                if roll ==  int(row[0]):
                    found = True
                    continue

                rows.append(row)

        if found:
            with open(Student.File_Name, "w", newline="") as f:
                writer = csv.writer(f)

                writer.writerow(header)

                writer.writerows(rows)

            print("\n--- Student Deleted Successfully ---")
        
        else:
            print("\n--- Student Not Found --- ")

    def update_Student(self):
        print()
        print("--- Update Student ---")
        print()
        while True:
            try:
                print()
                roll = int(input("Enter Roll-No: "))
                break
            except ValueError:
                print("Enter Roll-No in Digits !")

        rows = []
        found = False

        with open(Student.File_Name, "r") as f:
            reader = csv.reader(f)

            header = next(reader,None)

            for row in reader:
                if int(row[0]) == roll:
                    found = True
                    print("\nBlank Enter to Keep Old Values\n")
                    name = input("Enter New Name: ").title()
                    if name != "":
                        row[1] = name
                    branch = input("Enter New Branch: ").upper()
                    if branch != "":
                        row[2] = branch
                    email = input("Enter New Email: ")
                    if email != "":
                        row[3] = email
                    cgpa = input("Enter New CGPA: ")
                    if cgpa != "":
                        row[4] = float(cgpa)
                    skills = input("Enter New Skills: ")
                    if skills != "":
                        row[5] = skills
                
                rows.append(row)
            
        if found:
            with open(Student.File_Name, "w", newline="") as f:
                writer = csv.writer(f)
                writer.writerow(header)
                writer.writerows(rows)
            
            print("\n--- Student Updated Successfully ---")
        
        else:
            print("\n--- Student Not Found ---")