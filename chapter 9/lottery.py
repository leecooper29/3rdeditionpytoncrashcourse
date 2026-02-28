import random

lottery_pool = (1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 'A', 'B', 'C', 'D', 'E')

winning_combination = random.sample(lottery_pool, 4)

# Print the winning message
print("🎰 LOTTERY RESULTS 🎰")
print("-" * 40)
print(f"Winning combination: {winning_combination}")
print("-" * 40)
print("Any ticket matching these four numbers")
print("or letters wins a prize!")
print("\nGood luck! 🍀")