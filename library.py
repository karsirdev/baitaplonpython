from book import Book
from student import Student


class Library:
    def __init__(self):
        self.books = []
        self.students = []

    # ================= BOOK =================

    def find_book(self, book_id):
        for book in self.books:
            if book.id == book_id:
                return book
        return None

    def add_book(self):
        book_id = input("Book ID: ")
        title = input("Title: ")
        author = input("Author: ")

        while True:
            try:
                quantity = int(input("Quantity: "))
                if quantity < 0:
                    raise ValueError
                break
            except ValueError:
                print("Quantity must be a positive integer.")

        self.books.append(Book(book_id, title, author, quantity))
        print("Add book successfully.")

    def view_books(self):
        if not self.books:
            print("No books.")
            return

        for book in self.books:
            book.show_info()

    def search_book(self):
        book_id = input("Enter Book ID: ")
        book = self.find_book(book_id)

        if book:
            book.show_info()
        else:
            print("Book not found.")

    def delete_book(self):
        book_id = input("Enter Book ID: ")
        book = self.find_book(book_id)

        if book:
            self.books.remove(book)
            print("Delete successfully.")
        else:
            print("Book not found.")

    # ================= STUDENT =================

    def find_student(self, student_id):
        for student in self.students:
            if student.id == student_id:
                return student
        return None

    def add_student(self):
        student_id = input("Student ID: ")
        name = input("Name: ")
        class_name = input("Class: ")

        self.students.append(Student(student_id, name, class_name))
        print("Add student successfully.")

    def view_students(self):
        if not self.students:
            print("No students.")
            return

        for student in self.students:
            student.show_info()

    def search_student(self):
        student_id = input("Enter Student ID: ")
        student = self.find_student(student_id)

        if student:
            student.show_info()
        else:
            print("Student not found.")

    def delete_student(self):
        student_id = input("Enter Student ID: ")
        student = self.find_student(student_id)

        if student:
            self.students.remove(student)
            print("Delete successfully.")
        else:
            print("Student not found.")

    # ================= BORROW =================

    def borrow_book(self):
        student_id = input("Student ID: ")
        student = self.find_student(student_id)

        if not student:
            print("Student not found.")
            return

        book_id = input("Book ID: ")
        book = self.find_book(book_id)

        if not book:
            print("Book not found.")
            return

        if book.borrow():
            student.borrow_book(book_id)
            print("Borrow successfully.")
        else:
            print("Book is out of stock.")

    # ================= RETURN =================

    def return_book(self):
        student_id = input("Student ID: ")
        student = self.find_student(student_id)

        if not student:
            print("Student not found.")
            return

        book_id = input("Book ID: ")

        if student.return_book(book_id):
            book = self.find_book(book_id)

            if book:
                book.return_book()

            print("Return successfully.")
        else:
            print("Student did not borrow this book.")