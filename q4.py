def string_reverse(s):
    """
    Task 1
    - Create a function that reverses a given string (s).
    - s must be a string.
    - Return the reversed string.
    """
    if not(isinstance(s, str)):
        print("Input is not a string.")
        return s

    return s[:: -1]


# Task 2
# Invoke the function "string_reverse" using the following scenarios:
# - "Hello World"
# - "Python"
if __name__ == "__main__":
    result = string_reverse("hello world")
    print(f"hello world: {result}")

    result = string_reverse("Python")
    print(f"Python: {result}")