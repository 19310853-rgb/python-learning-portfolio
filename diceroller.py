import random

while True:
    roll1 = random.randint(1,6)
    roll2 = random.randint(1,6)
    print(f"You rolled a {roll1} and a {roll2}")
    again = input("Roll again? (y/n) ")
    if again.lower()!= "y":
        print("\033[1;31m" + "===  GOODBYE! ===" + "\033[0m")
        break
