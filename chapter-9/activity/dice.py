from random import randint

class Dice:
    """Represent a dice"""
    def __init__(self, sides = 6):
        """Initialize attributes for a dice"""
        self.sides = sides
        
    def roll_die(self):
        """Prints a random number between 1 and the number sides the die has"""
        for roll in range(10):
            print(randint(1, self.sides))
            

dices = Dice()   
dices.roll_die()
dices = Dice(10)   
dices.roll_die()
dices = Dice(20)   
dices.roll_die()