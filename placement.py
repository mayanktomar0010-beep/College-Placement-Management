import csv
import os
from datetime import datetime

class Placement:
    File_Name = "placements.csv"

    @staticmethod
    def create_file():
        if not os.path.exists(Placement.File_Name):
            with open(Placement.File_Name, "w", newline="") as f:
                writer = csv.writer(f)

                writer.writerow([
                    "Roll",
                    "Student-Name",
                    "Company-ID",
                    "Company-Name",
                    "Package",
                    "Placement-Date"
                ])

    def place_student(self):
        Placement.create_file()

        while True:
            roll = input("Enter Student's Roll-No: ")
            if roll.isdigit():
                break
            else:
                print()
                print("Enter Roll-No in Digits !")
                print()
        
        while True:
            try:
                print()
                c_id = int(input("Enter Company-ID: "))
                break
            except ValueError:
                print()
                print("Enter Company-ID in Digits !")
                print()

        while True:
            c_name = input("Enter Company Name: ").title()
            if c_name.isalpha():
                break
            else:
                print()
                print("Enter a Valid Company-Name !")
                print()
        
        while True:
            try:
                package = int(input("Enter Package: "))
                break
            except ValueError:
                print()
                print("Enter Package in Digits !")
                print()

        std_name = ""
        found = False

        with open("students_info.csv", "r") as f:

            reader = csv.reader(f)

            next(reader)

            rows = []

            for row in reader:
                if roll == row[0]:
                    found = True
                    std_name = row[1]
                    row[6] = "Placed"
                
                rows.append(row)
        
        if not found:
            print()
            print("--- Student Not Found ---")
            print()
            return
        
        with open("students_info.csv", "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow([
                "Roll",
                "Name",
                "Branch",
                "Email",
                "CGPA",
                "Skills",
                "Status"
            ])

            writer.writerows(rows)

        with open(Placement.File_Name, "a", newline="") as f:
            writer = csv.writer(f)
            writer.writerow([
                roll,
                std_name,
                c_id,
                c_name,
                package,
                datetime.now().strftime("%d-%m-%Y")
            ])

        print()
        print("--- Student Placed Successfully ---")
        print()

    def view_placements(self):
        Placement.create_file()

        with open(Placement.File_Name, "r") as f:
            reader = csv.reader(f)

            next(reader)

            found = False

            print("--- Displaying Student Data ---")

            for row in reader:
                found = True
                print("\n")
                print("----------------------")
                print("Roll-No       :", row[0])
                print("Student-Name  :", row[1])
                print("Company-ID    :", row[2])
                print("Company-Name  :", row[3])
                print("Package       :", row[4])
                print("Date          :", row[5])
                print("----------------------")

            if not found:
                print()
                print("--- No Placements Record ---")

    def search_placements(self):
        while True:
            try:
                print()
                roll = int(input("Enter Student's Roll-No: "))
                break
            except ValueError:
                print()
                print("Enter Roll-No in Digits !")
                print()

        with open(Placement.File_Name, "r") as f:
            reader = csv.reader(f)

            next(reader)

            for row in reader:
                if int(row[0]) == roll:
                    print()
                    print("--- Placement Found ---")
                    print()

                    print("Student :", row[1])
                    print("Company :", row[3])
                    print(f"Package : {row[4]}LPA")
                    print("Date :", row[5])

                    return
        
        print()
        print("--- No Placement Record Found ---")
        print()