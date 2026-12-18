import pickle
import hashlib
import unittest
import math
from pathlib import Path
import os

PROTOCOL = 4

OUTPUT_DIR = Path(os.environ.get("OUTPUT_DIR", "."))
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
# helper function. recieves pickled data and saves it together with its SHA-256 hash for later comparison
def save_the_pickle(pickled_data, filename): 
    pickled_hash = hashlib.sha256(pickled_data).hexdigest()
    with open(OUTPUT_DIR / filename, "w") as output_file:
        output_file.write(str(pickled_data) + "\n" + pickled_hash + "\n")

class TestClassPerson:
    def __init__(self, name, age):
        self.name = name
        self.age = age

class TestNestedClassGroup:
    def __init__(self, name, person):
        self.name = name
        self.person = person
 
####################################### Primitive Data type test cases #########################################
class PrimitiveDataTypes(unittest.TestCase):
    # Testing primitive data types

    # Testing the None data type
    def test_none(self):
        data = None
        pickled_data = pickle.dumps(data, protocol=PROTOCOL)
        unpickled_data = pickle.loads(pickled_data)
        self.assertEqual(data, unpickled_data)
        self.assertIs(type(data), type(unpickled_data))
        save_the_pickle(pickled_data, "none_test.txt") 

    # Testing the boolean data type
    def test_boolean(self):
        data = False
        pickled_data = pickle.dumps(data, protocol=PROTOCOL)
        unpickled_data = pickle.loads(pickled_data)
        self.assertEqual(data, unpickled_data)
        self.assertIs(type(data), type(unpickled_data))
        save_the_pickle(pickled_data, "boolean_test.txt")

    # Testing the integer data type
    def test_int(self):
        data = 5
        pickled_data = pickle.dumps(data, protocol=PROTOCOL)
        unpickled_data = pickle.loads(pickled_data)
        self.assertEqual(data, unpickled_data)
        self.assertIs(type(data), type(unpickled_data))
        save_the_pickle(pickled_data, "int_test.txt")

    # Testing a very large integer
    def test_large_int(self):
        data = 2 ** 1000
        pickled_data = pickle.dumps(data, protocol=PROTOCOL)
        unpickled_data = pickle.loads(pickled_data)
        self.assertEqual(data, unpickled_data)
        self.assertIs(type(data), type(unpickled_data))
        save_the_pickle(pickled_data, "large_int_test.txt")

    # Testing a negative integer
    def test_negative_int(self):
        data = -8
        pickled_data = pickle.dumps(data, protocol=PROTOCOL)
        unpickled_data = pickle.loads(pickled_data)
        self.assertEqual(data, unpickled_data)
        self.assertIs(type(data), type(unpickled_data))
        save_the_pickle(pickled_data, "negativ_int_test.txt")

    # Testing a ascii string when converted to a char
    def test_ascii_string(self):
        data = chr(65) # A
        pickled_data = pickle.dumps(data, protocol=PROTOCOL)
        unpickled_data = pickle.loads(pickled_data)
        self.assertEqual(data, unpickled_data)
        self.assertIs(type(data), type(unpickled_data))
        save_the_pickle(pickled_data, "ascii_str_test.txt")

    # Testing the bytes data type 
    def test_bytes(self):
        data = bytes(range(256))
        pickled_data = pickle.dumps(data, protocol=PROTOCOL)
        unpickled_data = pickle.loads(pickled_data)
        self.assertEqual(data, unpickled_data)
        self.assertIs(type(data), type(unpickled_data))
        save_the_pickle(pickled_data, "bytes_test.txt")

####################################### Data structure test cases #########################################
class DataStructures(unittest.TestCase):
    
    #Tests so a list of different datatypes is the same 
    def test_list(self):
        data_list = [8, 3, "97", -1, 67, 1007859396]
        pickled_data = pickle.dumps(data_list, protocol=PROTOCOL)
        unpickled_data = pickle.loads(pickled_data)
        self.assertEqual(data_list, unpickled_data)
        save_the_pickle(pickled_data, "list_test.txt")

    def test_tuple(self):
        tuple_data = ("1","2","3")
        pickled_data = pickle.dumps(tuple_data, protocol=PROTOCOL)
        unpickled_data = pickle.loads(pickled_data)
        self.assertEqual(tuple_data, unpickled_data)
        save_the_pickle(pickled_data, "tuple_test.txt")

    def test_dict(self):
        dict_data = {"name" : "Samuel", "age" : 21}
        pickled_data = pickle.dumps(dict_data, protocol=PROTOCOL)
        unpickled_data = pickle.loads(pickled_data)
        self.assertEqual(dict_data, unpickled_data)
        save_the_pickle(pickled_data, "dict_test.txt")

    def test_sets(self):
        set_data = {"apple", "banana", "Cherry"}
        pickled_data = pickle.dumps(set_data, protocol=PROTOCOL)
        unpickled_data = pickle.loads(pickled_data)
        self.assertEqual(set_data, unpickled_data)
        save_the_pickle(pickled_data, "set_test.txt")
    
    def test_frozen_sets(self):
        set_data = frozenset({"apple", "banana", "Cherry"})
        pickled_data = pickle.dumps(set_data, protocol=PROTOCOL)
        unpickled_data = pickle.loads(pickled_data)
        self.assertEqual(set_data, unpickled_data)
        save_the_pickle(pickled_data, "frozen_set_test.txt")

    def test_nested_dict(self):
        nested_dict = {
        "car1" : {"name" : "Volvo","year" : 2004}, 
        "car2" : {"name" : "Porsche","year" : 2020}}
        pickled_data = pickle.dumps(nested_dict, protocol=PROTOCOL)
        unpickled_data = pickle.loads(pickled_data)
        self.assertEqual(nested_dict, unpickled_data)
        save_the_pickle(pickled_data, "nested_dict_test.txt")

####################################### Floating point accuracy test cases #########################################
class FloatingPointAccuracyTests(unittest.TestCase):
#tests tat a floating point number has the exact same value
    def test_float(self):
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
        self.assertEqual(zero, unpickled_data)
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

    # We check that NaN from an invalid calculation (0.0 * inf) remains NaN
    def test_float_invalid_calculation(self):
        calc_result = 0.0 * float("inf")
        pickled_data = pickle.dumps(calc_result, protocol=PROTOCOL)
        unpickled_data = pickle.loads(pickled_data)
        self.assertTrue(math.isnan(unpickled_data))
        save_the_pickle(pickled_data, "float_test_invalid_calculation.txt")

    #Very small number
    def test_very_small_number(self):
        so_small_nr = 5e-324
        pickled_data = pickle.dumps(so_small_nr, protocol=PROTOCOL)
        unpickled_data = pickle.loads(pickled_data)
        self.assertEqual(so_small_nr, unpickled_data)
        save_the_pickle(pickled_data, "float_test_very_small_number.txt")

    #Very big number
    def test_very_large_number(self):
        so_big_nr = 1.7976931348623157e+308
        pickled_data = pickle.dumps(so_big_nr, protocol=PROTOCOL)
        unpickled_data = pickle.loads(pickled_data)
        self.assertEqual(so_big_nr, unpickled_data)
        save_the_pickle(pickled_data, "float_test_very_big_number.txt")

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

    # check so that a recursive dict has its values and self-reference
    def test_recursive_dict(self): 
        data_dict = {"name": "Samuel", "Age": 21}
        data_dict["dict"] = data_dict
        pickled_data = pickle.dumps(data_dict, protocol=PROTOCOL)
        unpickled_data = pickle.loads(pickled_data)
        self.assertEqual(data_dict["name"], unpickled_data["name"])
        self.assertIs(unpickled_data["dict"], unpickled_data) # we verify if the dict actually refers to itself
        save_the_pickle(pickled_data, "recursive_dict_test.txt")

    # check so that mutual recursion remains the same
    def test_mutual_recursion(self):
        list_a = [1,2,3]
        list_b = ["a", "b", "c"]
        list_a.append(list_b)
        list_b.append(list_a)
        pickled_data = pickle.dumps((list_a,list_b), protocol=PROTOCOL)
        unpickled_a, unpickled_b = pickle.loads(pickled_data)
        self.assertEqual(list_a[:3], unpickled_a[:3])
        self.assertEqual(list_b[:3], unpickled_b[:3])
        self.assertIs(unpickled_a[3], unpickled_b)
        self.assertIs(unpickled_b[3], unpickled_a)
        save_the_pickle(pickled_data, "mutual_recursive_test.txt")

    # Check that shared references in a tree still points to the same object
    def test_shared_reference_tree(self):
        shared_node = {"value": 42}
        tree = {
            "root": {
                "left": shared_node,
                "right": shared_node
            }
        }
        pickled_data = pickle.dumps(tree, protocol=PROTOCOL)
        unpickled_data = pickle.loads(pickled_data)

        self.assertEqual(tree, unpickled_data) 
        self.assertIs(unpickled_data["root"]["left"], unpickled_data["root"]["right"])
        save_the_pickle(pickled_data, "shared_reference_tree_test.txt")
        
        
class CustomClassesTests(unittest.TestCase):
    # Test class data type
    def test_class(self):
        data = TestClassPerson("Samuel", 21)
        pickled_data = pickle.dumps(data, protocol=PROTOCOL)
        unpickled_data = pickle.loads(pickled_data)
        self.assertEqual(data.name, unpickled_data.name)
        self.assertEqual(data.age, unpickled_data.age)
        self.assertIs(type(data), type(unpickled_data))
        save_the_pickle(pickled_data, "class_test.txt")

    # Test a class data type inside another class
    def test_group_class(self):
        data = TestNestedClassGroup("Programmers", TestClassPerson("Samuel", 21))
        pickled_data = pickle.dumps(data, protocol=PROTOCOL)
        unpickled_data = pickle.loads(pickled_data)
        self.assertEqual(data.name, unpickled_data.name)
        self.assertEqual(data.person.name, unpickled_data.person.name)
        self.assertEqual(data.person.age, unpickled_data.person.age)
        self.assertIs(type(data), type(unpickled_data))
        self.assertIs(type(data.person), type(unpickled_data.person))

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