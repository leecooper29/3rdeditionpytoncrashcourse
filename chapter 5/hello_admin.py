#checking usernames
# Create a list of usernames including 'admin'
usernames = ["cooper", "admin", "smith", "sharpshooter", "activesoftware", "specialsniper"]

# Check if the list is empty
if not usernames:
    print("We need to find some users!")
else:
    for user in usernames:
        if user == "admin":
            print("Hello admin, would you like to see a status report?")
        else:
            print(f"Hello {user}, thank you for logging in again.")

print("\n--- Testing with empty list ---")
usernames = []

if not usernames:
    print("We need to find some users!")
else:
    for user in usernames:
        if user == "admin":
            print("Hello admin, would you like to see a status report?")
        else:
            print(f"Hello {user}, thank you for logging in again.")

#checking username availability
current_users = ["lee", "zo", "greg", "steven", "ann"]
new_users = ["lee", "claire", "emma", "alicia"]

# Create a lowercase version of current_users for case-insensitive comparison
current_users_lower = [user.lower() for user in current_users]

print("Checking username availability:\n")

for user in new_users:
    if user.lower() in current_users_lower:
        print(f"Sorry, the username '{user}' is already taken. Please enter a new username.")
    else:
        print(f"The username '{user}' is available.")


