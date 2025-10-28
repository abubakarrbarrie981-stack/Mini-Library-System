# tests.py
from operations import *

books.clear()
members.clear()

assert add_book("1", "Book A", "Author A", "Fiction", 2) == "Book added."
assert add_member("M1", "User One", "one@mail") == "Member added."
assert borrow_book("M1", "1") == "Book borrowed."
assert borrow_book("M1", "1") == "Book borrowed."
assert borrow_book("M1", "1") == "No copies available."
assert return_book("M1", "1") == "Book returned."

print("All tests passed!")
