from book import Book
from member import Member
from staff import Staff


class BorrowTransaction:
    def __init__(self, book: Book, member: Member, staff: Staff, borrow_date):
        self.book = book
        self.member = member
        self.staff = staff
        self.borrow_date = borrow_date
        self.returned = False

    def borrow_book(self):
        if not self.book.is_borrowed:
            self.book.borrow()
            self.member.borrowed_books.append(self.book)
            self.returned = False
        else:
            print("Transaksi gagal. Buku sedang dipinjam.")

    def return_book(self):
        self.book.return_book()
        if self.book in self.member.borrowed_books:
            self.member.borrowed_books.remove(self.book)
        self.returned = True