#7.8 deli
sandwich_orders = ["ham and cheese", "blt", "chopped cheese"]
finished_sandwiches = []

while sandwich_orders:
    current_sandiwch = sandwich_orders.pop()
    print(f"I made your {current_sandiwch}")
    finished_sandwiches.append(current_sandiwch)

print("\nAll sandwiches that were made:")
for sandwich in finished_sandwiches:
    print(f"- {sandwich.capitalize()} sandwich")