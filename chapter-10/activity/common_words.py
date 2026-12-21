from pathlib import Path

filenames = ['constitution_of_the_USA.txt', 'pride_and_prejudice.txt']

for filename in filenames:
    path = Path(filename)
    contents = path.read_text(encoding='utf-8')
    
    print(f'{filename}')
    count = contents.lower().count('the')
    print(f"Occurrences of 'the': {count}")
    count = contents.lower().count('the ')
    print(f"Occurrences of 'the ': {count}\n")