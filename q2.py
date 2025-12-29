def find_and_replace(lst, find_val, replace_val):
    """
    Task 1
    - Create a function that searches for all occurrences of a value (find_val) in a given list (lst) and replaces them with another value (replace_val).
    - lst must be a list.
    - Return the modified list.
    """
    if type(lst) != list:
        raise TypeError("lst is not a list")
    length = len(lst)
    for i in range(length):
        if lst[i] == find_val:
            lst[i] = replace_val
    return lst


# Task 2
# Invoke the function "find_and_replace" using the following scenarios:
# - [1, 2, 3, 4, 2, 2], 2, 5
# - ["apple", "banana", "apple"], "apple", "orange"

if __name__ == "__main__":
    lst = [1, 2, 3, 4, 2, 2]
    find_val = 2
    replace_val = 5
    print(find_and_replace(lst, find_val, replace_val))

    lst = ["apple", "banana", "apple"]
    find_val = "apple"
    replace_val = "orange"
    print(find_and_replace(lst, find_val, replace_val))

