from book import Book
from student import Student

class Library:
    def __init__(self):
        self.books = []
        self.students = []

    # BOOK

    def add_book(self):
        id = input("Book ID: ")
        title = input("Title: ")
        author = input("Author: ")

        while True:
            try:
                quantity = int(input("Quantity: "))
                if quantity < 0:
                    raise ValueError

                break
            except:
                print("Quantity invalid!")

        self.books.append(Book(id,title,author,quantity))

    def view_books(self):
        if not self.books:
            print("Empty!")
            return

        for book in self.books:
            book.show_info()

    def find_book(self,id):
        for book in self.books:
            if book.id == id:
                return book
        return None

    def search_book(self):
        id=input("Book ID: ")

        book=self.find_book(id)

        if book:
            print(book)
        else:
            print("Book not found!")

    def delete_book(self):
        id=input("Book ID: ")

        book=self.find_book(id)

        if book:
            self.books.remove(book)
            print("Deleted!")
        else:
            print("Book not found!")

    # STUDENT

    def add_student(self):
        id=input("Student ID: ")
        name=input("Name: ")
        class_name=input("Class: ")

        self.students.append(Student(id,name,class_name))

    def view_students(self):
        if not self.students:
            print("Empty!")
            return

        for student in self.students:
            student.show_info()

    def find_student(self,id):
        for student in self.students:
            if student.id==id:
                return student
        return None

    def search_student(self):
        id=input("Student ID: ")

        student=self.find_student(id)

        if student:
            print(student)
        else:
            print("Student not found!")

    def delete_student(self):
        id=input("Student ID: ")

        student=self.find_student(id)

        if student:
            self.students.remove(student)
            print("Deleted!")
        else:
            print("Student not found!")

    # BORROW

    def borrow_book(self):
        sid=input("Student ID: ")
        bid=input("Book ID: ")

        student=self.find_student(sid)
        book=self.find_book(bid)

        if not student:
            print("Student not found!")
            return

        if not book:
            print("Book not found!")
            return

        if book.borrow():
            print("Borrow successful!")
        else:
            print("Out of stock!")

    # RETURN

    def return_book(self):
        bid=input("Book ID: ")

        book=self.find_book(bid)

        if book:
            book.return_book()
            print("Return successful!")
        else:
            print("Book not found!")