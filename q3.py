def update_dictionary(dct, key, value):
    """
    Task 1
    - Create a function that updates a dictionary (dct) with a new key-value pair.
    - If the key already exists in dct, print the original value, then update its value.
    - Return the updated dictionary.
    """
    if key in dct:
        print("Key {} already exists in dct".format(key))
        print("Original Value: {}".format(dct[key]))
        dct[key] = value
    else:
        print("Key {} does not exist in dct".format(key))
    print("Updated dct: {}".format(dct))
    return dct


# Task 2
# Invoke the function "update_dictionary" using the following scenarios:
# - {}, "name", "Alice"
# - {"age": 25}, "age", 26
if __name__ == "__main__":
    update_dictionary({}, "name", "Alice")
    update_dictionary({"age": 25}, "age", 26)
