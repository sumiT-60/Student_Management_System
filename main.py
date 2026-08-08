from student_manager import StudentManager


def display_menu():

    print("\n" + "=" * 45)
    print("      STUDENT MANAGEMENT SYSTEM")
    print("=" * 45)

    print("1. Add Student")
    print("2. View All Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Filter Students")
    print("7. Total Students")
    print("8. Exit")

    print("=" * 45)


def main():

    manager = StudentManager()

    while True:

        display_menu()

        try:

            choice = int(input("Enter your choice : "))

            if choice == 1:
                manager.add_student()

            elif choice == 2:
                manager.view_students()

            elif choice == 3:
                manager.search_student()

            elif choice == 4:
                manager.update_student()

            elif choice == 5:
                manager.delete_student()

            elif choice == 6:
                manager.filter_students()

            elif choice == 7:
                print(f"\nTotal Students : {manager.total_students()}")

            elif choice == 8:
                print("\nThank You for using Student Management System.")
                break

            else:
                print("\nInvalid Choice. Try Again.")

        except ValueError:
            print("\nPlease enter a valid number.")


if __name__ == "__main__":
    main()