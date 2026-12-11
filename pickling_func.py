import pickle
import hashlib
import unittest
import sys

PROTOCOL = 4

output_file = open("dumpen.txt", "w")

data = [8, 3, "97", -1, 67, 1007859396]

pickled_data = pickle.dumps(data, protocol=PROTOCOL)
unpickled_data = pickle.loads(pickled_data)
if data == unpickled_data:
    pickled_hash = hashlib.sha256(pickled_data).hexdigest()
else:
    sys.exit(1)

output_file.write(str(pickled_data) + "\n" + pickled_hash + "\n")

output_file.close()