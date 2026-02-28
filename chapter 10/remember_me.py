from pathlib import Path
import json
def greet_user():
    """Greet the user by name."""
path = Path('username.json')
if path.exists():
    contents = path.read_text()
    username = json.loads(contents)
    print(f"Welcome back, {username}!")
else:
    username = input("What is your name? ")
    contents = json.dumps(username)

print(f"We'll remember you when you come back, {username}!")

greet_user()

#this code can be refactored more
#just leave it like it