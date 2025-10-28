# operations.py

# Data Structures
books = {}  # ISBN -> {title, author, genre, total_copies, available_copies}
members = []  # list of {member_id, name, email, borrowed_books}
genres = ("Fiction", "Non-Fiction", "Sci-Fi", "History", "Biography")


# Helper Function
def find_member(member_id):
    for m in members:
        if m["member_id"] == member_id:
            return m
    return None


def add_book(isbn, title, author, genre, total_copies):
    if isbn in books:
        return "Book already exists."
    if genre not in genres:
        return "Invalid genre."
    books[isbn] = {
        "title": title,
        "author": author,
        "genre": genre,
        "total_copies": total_copies,
        "available_copies": total_copies
    }
    return "Book added."


def add_member(member_id, name, email):
    if find_member(member_id):
        return "Member already exists."
    members.append({"member_id": member_id, "name": name, "email": email, "borrowed_books": []})
    return "Member added."


def search_books(keyword):
    result = []
    for isbn, details in books.items():
        if keyword.lower() in details["title"].lower() or keyword.lower() in details["author"].lower():
            result.append((isbn, details))
    return result


def update_book(isbn, **updates):
    if isbn not in books:
        return "Book not found."
    books[isbn].update(updates)
    return "Book updated."


def update_member(member_id, **updates):
    member = find_member(member_id)
    if not member:
        return "Member not found."
    member.update(updates)
    return "Member updated."


def delete_book(isbn):
    if isbn not in books:
        return "Book not found."
    if books[isbn]["available_copies"] != books[isbn]["total_copies"]:
        return "Cannot delete book; it is borrowed."
    del books[isbn]
    return "Book deleted."


def delete_member(member_id):
    member = find_member(member_id)
    if not member:
        return "Member not found."
    if member["borrowed_books"]:
        return "Cannot delete member; books are borrowed."
    members.remove(member)
    return "Member deleted."


def borrow_book(member_id, isbn):
    member = find_member(member_id)
    if not member:
        return "Member not found."
    if isbn not in books:
        return "Book not found."
    if len(member["borrowed_books"]) >= 3:
        return "Borrow limit reached."
    if books[isbn]["available_copies"] == 0:
        return "No copies available."

    books[isbn]["available_copies"] -= 1
    member["borrowed_books"].append(isbn)
    return "Book borrowed."


def return_book(member_id, isbn):
    member = find_member(member_id)
    if not member:
        return "Member not found."
    if isbn not in member["borrowed_books"]:
        return "This book was not borrowed."

    books[isbn]["available_copies"] += 1
    member["borrowed_books"].remove(isbn)
    return "Book returned."
