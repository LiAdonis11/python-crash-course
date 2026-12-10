from random import choice

lottery = (1,2,3,4,5,6,7,8,9,10, 'a', 'b', 'c', 'd', 'e')
winner = []

print("Any ticket matching these wins the prize:")


while len(winner) < 4:
    winners = choice(lottery)
    
    if winners not in winner:
        winner.append(winners)     
print(f"{winner}")



