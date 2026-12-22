from pathlib import Path
import json

path = Path('num.json')
number = int(input("Enter your favorite number: "))
contents = json.dumps(number)
path.write_text(contents)

