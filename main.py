import student
s = student.Student()

import company
c = company.Company()

import placement
p = placement.Placement()

while True:
    print()
    print("--- COLLEGE PLACEMENT SYSTEM ---")
    print()
    print("Enter 1 for Student Management")
    print("Enter 2 for College Management")
    print("Enter 3 for Placement Management")
    print("Enter 4 to Exit\n")

    try:
        choice = int(input("Enter(1/2/3/4): "))

        print("\n--------------------------------")

        if choice == 1:
            while True:

                print()
                print("---STUDENT MANAGEMENT---")
                print()
                print("Enter 1 to Add Student")
                print("Enter 2 to View Students")
                print("Enter 3 to Search Student")
                print("Enter 4 to Update Student")
                print("Enter 5 to Delete Student")
                print("Enter 6 for Main Menu\n")

                std_choice = int(input("Enter(1/2/3/4/5/6): "))
                print("\n--------------------------------")

                match std_choice:
                    case 1 : s.add_student()
                    case 2 : s.view_student()
                    case 3 : s.search_student()
                    case 4 : s.update_Student()
                    case 5 : s.delete_student()
                    case 6 : break

        elif choice == 2:
            while True:

                print()
                print("---COMPANY MANAGEMENT---")
                print()
                print("Enter 1 to Add Company")
                print("Enter 2 to View Companies")
                print("Enter 3 to Search Company")
                print("Enter 4 to Update Company")
                print("Enter 5 to Delete Company")
                print("Enter 6 for Main Menu\n")

                cmpny_choice = int(input("Enter(1/2/3/4/5/6): "))
                print("\n--------------------------------")

                match cmpny_choice:
                    case 1 : c.add_company()
                    case 2 : c.view_company()
                    case 3 : c.search_company()
                    case 4 : c.update_company()
                    case 5 : c.delete_company()
                    case 6 : break
        
        elif choice == 3:
            while True:

                print()
                print("Enter 1 to Add Placement")
                print("Enter 2 to View Placements")
                print("Enter 3 to Search Placement")
                print("Enter 4 for Main Menu\n")

                placement_choice = int(input("Enter(1/2/3/4): "))
                print("\n--------------------------------")

                match placement_choice:
                    case 1: p.place_student()
                    case 2: p.view_placements()
                    case 3: p.search_placements()
                    case 4: break
        
        elif choice == 4:
            print()
            print("--- Logging Off ---")
            print("--- GOODBYE ---")
            break

        elif choice > 4:
            print()
            print("Enter a Number between 1-4 !")
    
    except ValueError:
        print()
        print("Please Enter a Valid Input to Proceed!")
        print()