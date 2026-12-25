from pathlib import Path

name = input('Type your name: ')

path = Path('guest.txt')
path.write_text(name)