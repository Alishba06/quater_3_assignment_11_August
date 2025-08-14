

from tools import search_book, check_availability, member_check

def search_book_tool(book_name: str):
    found = search_book(book_name)
    return f"Book found: {found}"

def check_availability_tool(book_name: str, member_id: int):
    valid = member_check(member_id)
    available = check_availability(book_name, valid)
    return f"Copies available: {available}" if valid else available
