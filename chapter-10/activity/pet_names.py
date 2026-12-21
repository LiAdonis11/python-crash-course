from pathlib import Path

filenames = ['cats.txt', 'dogs.txt', 'parrots.txt']

for filename in filenames:
    path = Path(filename)

    try:
        contents = path.read_text(encoding='utf-8')
    except FileNotFoundError:
        # print(f'Sorry the file {path} does not exist.')
        pass
    else:
        print(contents)
    

