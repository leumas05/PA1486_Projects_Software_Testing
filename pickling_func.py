import pickle
import hashlib
import unittest

PROTOCOL = 4

class StandardListTest(unittest.TestCase):
    def test_list(self):
        data_list = [8, 3, "97", -1, 67, 1007859396]
        pickled_data = pickle.dumps(data_list, protocol=PROTOCOL)
        unpickled_data = pickle.loads(pickled_data)
        self.assertEqual(data_list, unpickled_data)
        pickled_hash = hashlib.sha256(pickled_data).hexdigest()
        with open("dumpen.txt", "w") as output_file:
            output_file.write(str(pickled_data) + "\n" + pickled_hash + "\n")

class FloatingPointAccuracy(unittest.TestCase):
    def test_float_pickle(self):
        float_nr = 0.111111111111111111
        pickled_data = pickle.dumps(float_nr,protocol=PROTOCOL)
        unpickled_data = pickle.loads(pickled_data)
        self.assertEqual(float_nr, unpickled_data)
        pickled_hash = hashlib.sha256(pickled_data).hexdigest()
        with open("dumpen.txt", "w") as output_file:
            output_file.write(str(pickled_data) + "\n" + pickled_hash + "\n")

    def test_float_pickle_calc(self):
        pass

if __name__ == "__main__":
    unittest.main()