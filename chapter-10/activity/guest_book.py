from pathlib import Path

names = ''
print('Enter (stop) to stop the program')
while True:   
    name = input('Enter your name: ')
    if name == 'stop':
        break
    names += name + '\n'

path = Path('guest_book.txt')
path.write_text(names)
    
    