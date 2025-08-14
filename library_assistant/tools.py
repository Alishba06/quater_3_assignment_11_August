from books_db import books

def search_book(book_name: str):
    return book_name in books

def check_availability(book_name: str, user_valid: bool):
    if not user_valid:
        return "Only registered members can check availability."
    return books.get(book_name, 0)

def member_check(member_id: int):
    # Example: valid member IDs 1-100
    return member_id in range(1, 101)
