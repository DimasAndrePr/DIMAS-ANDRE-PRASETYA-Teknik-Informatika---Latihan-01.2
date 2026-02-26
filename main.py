from book import Book
from member import Member
from staff import Staff
from BorrowTransaction import BorrowTransaction

book1 = Book("Python OOP", "Prasetya", "12345")
member1 = Member("Dimas", "dimas1")
staff1 = Staff("Andre", "andre2")

transaction1 = BorrowTransaction(book1, member1, staff1, "2025-03-01")

transaction1.borrow_book()
transaction1.return_book()