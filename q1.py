def swap(x, y):
    """
    Task 1
    - Create a function that would swap the value of x and y using only x and y as variables.
    - x and y must be numeric.
    - Return -1 if x and y is not numeric, and
    - print the swapped values if both x and y are numeric.
    """
    if not (isinstance(x, int) or isinstance(x, float)) or not (isinstance(y, int) or isinstance(y, float)):
       # print("Invalid input")
        return -1

    x = x + y
    y = x - y
    x = x - y

    print(f"x = {x}, y= {y}")
    return 0




# Task 2
# Invoke the function "swap" using the following scenarios:
# - "Apple", 10
# - 9, 17
if __name__ == "__main__":
    result = swap("Apple", 10)
    print(result)

    result = swap(9, 17)
    print(result)
