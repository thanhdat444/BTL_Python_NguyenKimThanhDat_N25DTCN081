from library import Library

library = Library()

while True:
    print("""
========== LIBRARY MANAGEMENT ==========

1. Add Book
2. View Books
3. Search Book
4. Delete Book
5. Add Student
6. View Students
7. Search Student
8. Delete Student
9. Borrow Book
10. Return Book
0. Exit
""")

    choice=input("Choice: ")

    match choice:
        case "1":
            library.add_book()

        case "2":
            library.view_books()

        case "3":
            library.search_book()

        case "4":
            library.delete_book()

        case "5":
            library.add_student()

        case "6":
            library.view_students()

        case "7":
            library.search_student()

        case "8":
            library.delete_student()

        case "9":
            library.borrow_book()

        case "10":
            library.return_book()

        case "0":
            print("Goodbye!")
            break

        case _:
            print("Invalid choice!")