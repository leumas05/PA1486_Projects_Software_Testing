import pickle
import hashlib
import unittest
import math

PROTOCOL = 4

def save_the_pickle(pickled_data, filename):
    pickled_hash = hashlib.sha256(pickled_data).hexdigest()
    with open(filename, "w") as output_file:
        output_file.write(str(pickled_data) + "\n" + pickled_hash + "\n")

class StandardListTest(unittest.TestCase):
    def test_list(self):
        data_list = [8, 3, "97", -1, 67, 1007859396]
        pickled_data = pickle.dumps(data_list, protocol=PROTOCOL)
        unpickled_data = pickle.loads(pickled_data)
        self.assertEqual(data_list, unpickled_data)
        save_the_pickle(pickled_data, "list_test.txt")

class FloatingPointAccuracy(unittest.TestCase):
    def test_float_pickle(self):
        float_nr = 0.111111111111111111
        pickled_data = pickle.dumps(float_nr, protocol=PROTOCOL)
        unpickled_data = pickle.loads(pickled_data)
        self.assertEqual(float_nr, unpickled_data)
        save_the_pickle(pickled_data, "float_test.txt")

    def test_float_pickle_calc(self):
        float_nr = 0.111111111111111111
        calc_result = (1 / 3) * float_nr
        pickled_data = pickle.dumps(calc_result, protocol=PROTOCOL)
        unpickled_data = pickle.loads(pickled_data)
        self.assertEqual(unpickled_data, calc_result)
        save_the_pickle(pickled_data, "float_test_calc.txt")

    def test_float_edge_case_zero(self):
        zero = -0.0
        pickled_data = pickle.dumps(zero, protocol=PROTOCOL)
        unpickled_data = pickle.loads(pickled_data)
        self.assertEqual(math.copysign(1.0, unpickled_data), math.copysign(1.0, zero))
        save_the_pickle(pickled_data, "float_test_edge_case_zero.txt")

    def test_float_infinity(self):
        calc_result = 0.0 * float("inf")
        pickled_data = pickle.dumps(calc_result, protocol=PROTOCOL)
        unpickled_data = pickle.loads(pickled_data)
        self.assertEqual(unpickled_data, calc_result)
        save_the_pickle(pickled_data, "float_test_infinity.txt")

if __name__ == "__main__":
    unittest.main()
