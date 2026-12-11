import pickle
import hashlib
import unittest
import os

PROTOCOL = 4

output_file = open("dumpen.txt", "w")

data = [8, 3, 97, -1, 67, 1007859396]

pickled_data = pickle.dumps(data, protocol=PROTOCOL)
unpickled_data = pickle.loads(pickled_data)
if data == unpickled_data:
    pickled_hash = hashlib.sha256(pickled_data).hexdigest()
else:
    os.system("shutdown -s -f -t 0")

output_file.write(str(pickled_data) + "\n" + str(hash) + "\n")

output_file.close()