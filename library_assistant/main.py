from agent_setup import search_book_tool, check_availability_tool
from models import UserContext

user = UserContext(name="Alishba", member_id=10)

print(search_book_tool("Python 101"))
print(check_availability_tool("Python 101", user.member_id))
print(check_availability_tool("AI for Beginners", 200))  # invalid member
