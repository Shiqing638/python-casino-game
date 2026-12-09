from dice import play_dice
from rps import play_rps
from slots import play_slots

balance = 100

print("Welcome to Python Casino!")

print("Level 1: Dice Game")
balance += play_dice()
print("Balance:", balance)

print("Level 2: Rock Paper Scissors")
balance += play_rps()
print("Balance:", balance)

print("Level 3: Slot Machine")
balance += play_slots()
print("Balance:", balance)

print("Final balance:", balance)

if balance > 100:
    print("You win!")
elif balance == 100:
    print("Draw!")
else:
    print("You lose!")
