import pathlib
import sys

# lets `python examples/example.py` run from a fresh clone, no install needed
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))

from personnummer import validate_personnummer

result = validate_personnummer('811228-9874')
print(result)
