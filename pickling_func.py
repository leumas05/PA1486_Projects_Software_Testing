import pickle
from pathlib import Path
import filecmp

source_path = Path(__file__).with_name("example_data.py")
pickle_path = Path(__file__).with_name("data_tic.pkl")
restored_path = Path(__file__).with_name("example_data_unpickled.py")
source = source_path.read_bytes()

with pickle_path.open("wb") as file:
    pickle.dump(source, file)

with pickle_path.open("rb") as file:
    loaded_source = pickle.load(file)

restored_path.write_bytes(loaded_source)
print(f"Restored file: {restored_path}")
if filecmp.cmp("example_data.py", "example_data_unpickled.py"):
    print("True")
else:
    print("False")