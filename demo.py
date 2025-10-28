# demo.py
from operations import *

print(add_book("101", "Born a Crime", "Trevor Noah", "Biography", 4))
print(add_book("102", "Dune", "Frank Herbert", "Sci-Fi", 3))

print(add_member("M1", "John Doe", "john@example.com"))
print(add_member("M2", "Alice Mark", "alice@example.com"))

print(borrow_book("M1", "101"))
print(borrow_book("M1", "102"))

print(search_books("Trevor"))

print(return_book("M1", "101"))
print(delete_book("101"))  # should fail if still borrowed

print("Done demo!")
