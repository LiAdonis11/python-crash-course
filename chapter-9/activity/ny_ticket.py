from random import choice

lottery = (1,2,3,4,5,6,7,8,9,10, 'a', 'b', 'c', 'd', 'e')

my_ticket = [1, 2, 3, 4]
attempts = 0

while True:
    winner = []
    
    while len(winner) < 4:
        winners = choice(lottery)
        
        if winners not in winner:
            winner.append(winners)
    
    attempts += 1
    
    if my_ticket == winner:
        break

print(f"It takes {attempts} to get a winning ticket.")