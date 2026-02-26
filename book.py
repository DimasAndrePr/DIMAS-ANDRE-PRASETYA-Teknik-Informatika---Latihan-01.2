class Book:
    def __init__(self, title, author, isbn):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.is_borrowed = False

    def borrow(self):
        if not self.is_borrowed:
            self.is_borrowed = True
            print(f"Buku '{self.title}' berhasil dipinjam.")
        else:
            print(f"Buku '{self.title}' sedang dipinjam.")

    def return_book(self):
        self.is_borrowed = False
        print(f"Buku '{self.title}' telah dikembalikan.")