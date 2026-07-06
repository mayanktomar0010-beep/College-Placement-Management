import csv
import os

class Company:
    File_Name = "companies.csv"

    def __init__(self, company_id=0, company_name="", location="", package=0, min_cgpa=0.0, skills=""):
        self.company_id = company_id
        self.company_name = company_name
        self.location = location
        self.package = package
        self.min_cgpa = min_cgpa
        self.skills = skills
    
    @staticmethod
    def create_file():
        if not os.path.exists(Company.File_Name):
            with open(Company.File_Name, "w", newline="") as f:
                writer = csv.writer(f)
                writer.writerow([
                    "Company-ID",
                    "Company-Name",
                    "Location",
                    "Package",
                    "Min CGPA",
                    "Required Skills"
                ])
    
    def add_company(self):
        Company.create_file()

        while True:
            try:
                print()
                self.company_id = int(input("Enter Company-ID: "))
                break
            except ValueError:
                print()
                print("Enter Company-ID in Digits !")
                print()

        with open(Company.File_Name,"r") as f:
            reader = csv.reader(f)
            next(reader)

            for row in reader:
                if int(row[0]) == self.company_id:
                    print()
                    print("---Company-ID already Exists---")
                    return
        while True:
            self.company_name = input("Enter Company-Name: ").title()
            if self.company_name.replace(" ", "").isalpha():
                break
            else:
                print()
                print("Enter a Valid Company-Name !")
                print()

        while True:
            self.location = input("Enter Location: ").title()
            if self.location.replace(" ", "").isalnum():
                break 
            else:
                print()
                print("Enter a Valid Location !")
                print()

        while True:
            try:
                self.package = int(input("Enter Package: "))
                break
            except ValueError:
                print()
                print("Enter Package in Digits !")
                print()

        while True:
            try:
                self.min_cgpa = float(input("Enter Minimum CGPA required: "))
                if 0<=self.min_cgpa<=10:
                    break
                else:
                    print("CGPA must be between 0-10")
            except ValueError:
                print()
                print("Enter CGPA in Decimal")
                print()
        
        while True:
            self.skills = input("Enter Skills: ")
            if self.skills.replace(" ", "").isalpha():
                break
            else:
                print()
                print("Enter a Valid Skill !")
                print()

        with open(Company.File_Name, "a", newline="") as f:
            writer = csv.writer(f)

            writer.writerow([
                self.company_id,
                self.company_name,
                self.location,
                self.package,
                self.min_cgpa,
                self.skills
            ])

        print("\n---Company Added Successfully---")

    def view_company(self):
        Company.create_file()

        with open(Company.File_Name, "r") as f:
            reader = csv.reader(f)

            next(reader)

            found = False

            for row in reader:
                found = True

                print()
                print("Displaying Companies")
                print()
                print("---------------------")
                print("Company-ID   :", row[0])
                print("Company-Name :", row[1])
                print("Location     :", row[2])
                print("Package      :", row[3])
                print("Min CGPA     :", row[4])
                print("Skills       :", row[5])
                print("---------------------")
            
            if not found:
                print("\n--- No Companies Found ---")

    def search_company(self):
        print()
        while True:
            try:
                print()
                cid = int(input("Enter Company-ID: "))
                break
            except ValueError:
                print("Enter Company-ID in Digits !")

        with open(Company.File_Name, "r") as f:
            reader = csv.reader(f)
            next(reader)

            for row in reader:
                if int(row[0]) == cid:
                    print()
                    print("Company Found")
                    print()
                    print("---------------------")
                    print("Company-ID   :", row[0])
                    print("Company-Name :", row[1])
                    print("Location     :", row[2])
                    print("Package      :", row[3])
                    print("Min CGPA     :", row[4])
                    print("Skills       :", row[5])
                    print("---------------------")

                    return
        print("\n--- Company Not Found ---")
    
    def update_company(self):
        while True:
            try:
                print()
                cid = int(input("Enter Company-ID: "))
                break
            except ValueError:
                print("Enter Company-ID in Digits !")

        rows = []
        found = False

        with open(Company.File_Name, "r") as f:
            reader = csv.reader(f)
            header = next(reader)

            for row in reader:
                if int(row[0]) == cid:
                    found = True
                    print("\nLeave blank to keep old values.\n")
                    c_name = input("Enter new Company-Name: ")
                    if c_name != "":
                        row[1] = c_name
                    
                    c_location = input("Enter new Loaction: ")
                    if c_location != "":
                        row[2] = c_location
                    
                    pkg = input("Enter new Package: ")
                    if pkg != "":
                        row[3] = pkg

                    min_cgpa = input("Enter new Minimun CGPA: ")
                    if min_cgpa != "":
                        row[4] = min_cgpa

                    skills = input("Enter new Skills: ")
                    if skills != "":
                        row[5] = skills
                    
                rows.append(row)
            
            if found:
                with open(Company.File_Name, "w", newline="") as f:
                    writer = csv.writer(f)
                    writer.writerow(header)
                    writer.writerows(rows)
                
                print("\n--- Company Updated Successfully ---")
            
            else:
                print("\n--- No Company Found ---")
    
    def delete_company(self):
        while True:
            try:
                print()
                cid = int(input("Enter Company-ID: "))
                break
            except ValueError:
                print("Enter Company-ID in Digits !")

        rows = []
        found = False

        with open(Company.File_Name, "r") as f:
            reader = csv.reader(f)

            header = next(reader)

            for row in reader:
                if int(row[0]) == cid:
                    found = True
                    continue
                
                rows.append(row)

        if found:
            with open(Company.File_Name, "w", newline="") as f:

                writer = csv.writer(f)

                writer.writerow(header)
                writer.writerows(rows)
            
            print("\n--- Company Deleted Successfully ---")
        
        else:
            print("\n--- Company Not Found ---")