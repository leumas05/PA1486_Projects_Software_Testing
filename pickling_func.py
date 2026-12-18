import pickle
import hashlib
import unittest
import math
from pathlib import Path

PROTOCOL = 4
# helper function. recieves pickled data and saves it together with its SHA-256 hash for later comparison
def save_the_pickle(pickled_data, filename): 
    pickled_hash = hashlib.sha256(pickled_data).hexdigest()
    with open(filename, "w") as output_file:
        output_file.write(str(pickled_data) + "\n" + pickled_hash + "\n")


class StandardListTests(unittest.TestCase):
    
    #Tests so a list of different datatypes is the same 
    def test_list(self):
        data_list = [8, 3, "97", -1, 67, 1007859396]
        pickled_data = pickle.dumps(data_list, protocol=PROTOCOL)
        unpickled_data = pickle.loads(pickled_data)
        self.assertEqual(data_list, unpickled_data)
        save_the_pickle(pickled_data, "list_test.txt")

####################################### Floating point accuracy test cases #########################################
class FloatingPointAccuracyTests(unittest.TestCase):
#tests tat a floating point number has the exact same value
    def test_float_pickle(self):
        float_nr = 0.111111111111111111
        pickled_data = pickle.dumps(float_nr, protocol=PROTOCOL)
        unpickled_data = pickle.loads(pickled_data)
        self.assertEqual(float_nr, unpickled_data)
        save_the_pickle(pickled_data, "float_test.txt")

# Result of a floating point calculation is exact same value
    def test_float_pickle_calc(self):
        float_nr = 0.111111111111111111
        calc_result = (1 / 3) * float_nr
        pickled_data = pickle.dumps(calc_result, protocol=PROTOCOL)
        unpickled_data = pickle.loads(pickled_data)
        self.assertEqual(unpickled_data, calc_result)
        save_the_pickle(pickled_data, "float_test_calc.txt")

#We check if the negative sign remains after pickling !!PROBLEM!! IT DOES NOT CHECK IF ITS THE SAME NUMBER
    def test_float_edge_case_zero(self):
        zero = -0.0
        pickled_data = pickle.dumps(zero, protocol=PROTOCOL)
        unpickled_data = pickle.loads(pickled_data)
        self.assertEqual(math.copysign(1.0, unpickled_data), math.copysign(1.0, zero))
        save_the_pickle(pickled_data, "float_test_edge_case_zero.txt")
        
# We check that positive infinity remains the same
    def test_float_infinity(self):
        calc_result = float("inf")
        pickled_data = pickle.dumps(calc_result, protocol=PROTOCOL)
        unpickled_data = pickle.loads(pickled_data)
        self.assertEqual(calc_result, unpickled_data)
        save_the_pickle(pickled_data, "float_test_infinity.txt")
# same for negative infinity 
    def test_float_negative_infinity(self):
        calc_result = float("-inf")
        pickled_data = pickle.dumps(calc_result, protocol=PROTOCOL)
        unpickled_data = pickle.loads(pickled_data)
        self.assertEqual(calc_result,unpickled_data)
        save_the_pickle(pickled_data, "float_test_negative_infinity.txt")
        
# We check that NaN (Not a Number) remains
    def test_float_nan(self):
        calc_result = float("nan")
        pickled_data = pickle.dumps(calc_result, protocol=PROTOCOL)
        unpickled_data = pickle.loads(pickled_data)
        self.assertTrue(math.isnan(unpickled_data))
        save_the_pickle(pickled_data, "float_test_nan.txt")
        
    def test_float_invalid_calculation(self):
        calc_result = 0.0 * float("inf")
        pickled_data = pickle.dumps(calc_result, protocol=PROTOCOL)
        unpickled_data = pickle.loads(pickled_data)
        self.assertTrue(math.isnan(unpickled_data))
        save_the_pickle(pickled_data, "float_test_invalid_calculation.txt")
        

####################################### recursive data structure test cases #########################################
class RecursiveDataStructuresTests(unittest.TestCase): 
    # check so that a recursive list has its values and self-reference
    def test_recursive_list(self): 
        data_list = [1,2,3]
        data_list.append(data_list)
        pickled_data = pickle.dumps(data_list, protocol=PROTOCOL)
        unpickled_data = pickle.loads(pickled_data)
        self.assertEqual(data_list[:3], unpickled_data[:3])
        self.assertIs(unpickled_data[3], unpickled_data) # we verify if the list actually is the same as the list the 4th item refers to 
        save_the_pickle(pickled_data, "recursive_list_test.txt")

    def test_recursive_dict(self): 
        data_dict = {"name": "Samuel", "Age": 21}
        data_dict["dict"] = data_dict
        pickled_data = pickle.dumps(data_dict, protocol=PROTOCOL)
        unpickled_data = pickle.loads(pickled_data)
        self.assertEqual(data_dict["name"], unpickled_data["name"])
        self.assertIs(unpickled_data["dict"], unpickled_data) # we verify if the dict actually refers to itself
        save_the_pickle(pickled_data, "recursive_dict_test.txt")

##################################### Image data test cases #####################################################
class ImageDataTests(unittest.TestCase):
    def test_image_data(self):
        with open("img/cat.jpg", "rb") as f:
            img_bytes = f.read()
        pickled_data = pickle.dumps(img_bytes, protocol=PROTOCOL)
        unpickled_data = pickle.loads(pickled_data)
        self.assertEqual(img_bytes, unpickled_data)
        save_the_pickle(pickled_data, "img_bytes_test.txt")

    def test_image_path(self):
        img_path = Path("img/cat.jpg")
        pickled_data = pickle.dumps(img_path, protocol=PROTOCOL)
        unpickled_data = pickle.loads(pickled_data)
        self.assertEqual(img_path, unpickled_data)
        save_the_pickle(pickled_data, "img_path_test.txt")

if __name__ == "__main__":
    unittest.main()
