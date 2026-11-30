PAIRS = [
    # Variables
    ("What is a variable?", "A variable stores a value."),
    ("What does a variable do?", "A variable stores a value."),
    ("Define a variable.", "A variable stores a value."),
    ("Why use variables?", "A variable stores a value."),

    # Integer
    ("What is an integer?", "An integer is a whole number."),
    ("What is int?", "An integer is a whole number."),
    ("Define an integer.", "An integer is a whole number."),
    ("What does int mean?", "An integer is a whole number."),

    # Float
    ("What is a float?", "A float is a decimal number."),
    ("Define a float.", "A float is a decimal number."),
    ("What does float mean?", "A float is a decimal number."),
    ("What is a floating point number?", "A float is a decimal number."),

    # String
    ("What is a string?", "A string is a sequence of characters."),
    ("What is str?", "A string is a sequence of characters."),
    ("Define a string.", "A string is a sequence of characters."),
    ("What does str mean?", "A string is a sequence of characters."),

    # Boolean
    ("What is a boolean?", "A boolean is True or False."),
    ("What is bool?", "A boolean is True or False."),
    ("Define a boolean.", "A boolean is True or False."),
    ("What does bool mean?", "A boolean is True or False."),

    # List
    ("What is a list?", "A list is an ordered mutable collection."),
    ("Define a list.", "A list is an ordered mutable collection."),
    ("What does a list store?", "A list is an ordered mutable collection."),
    ("Explain a Python list.", "A list is an ordered mutable collection."),

    # Tuple
    ("What is a tuple?", "A tuple is an ordered immutable collection."),
    ("Define a tuple.", "A tuple is an ordered immutable collection."),
    ("Explain a tuple.", "A tuple is an ordered immutable collection."),
    ("What is a Python tuple?", "A tuple is an ordered immutable collection."),

    # Dictionary
    ("What is a dictionary?", "A dictionary stores key-value pairs."),
    ("What is a dict?", "A dictionary stores key-value pairs."),
    ("Define a dictionary.", "A dictionary stores key-value pairs."),
    ("What does a dictionary store?", "A dictionary stores key-value pairs."),

    # Set
    ("What is a set?", "A set stores unique elements."),
    ("Define a set.", "A set stores unique elements."),
    ("Explain a set.", "A set stores unique elements."),
    ("What does a set store?", "A set stores unique elements."),

    # Function
    ("What is a function?", "A function is a reusable block of code."),
    ("Define a function.", "A function is a reusable block of code."),
    ("Explain a function.", "A function is a reusable block of code."),
    ("Why use functions?", "A function is a reusable block of code."),

    # Loop
    ("What is a loop?", "A loop repeats a block of code."),
    ("Define a loop.", "A loop repeats a block of code."),
    ("What does a loop do?", "A loop repeats a block of code."),
    ("Why use loops?", "A loop repeats a block of code."),

    # For loop
    ("What is a for loop?", "A for loop iterates over a sequence."),
    ("Explain a for loop.", "A for loop iterates over a sequence."),
    ("Define a for loop.", "A for loop iterates over a sequence."),
    ("What does a for loop do?", "A for loop iterates over a sequence."),

    # While loop
    ("What is a while loop?", "A while loop repeats while a condition is true."),
    ("Define a while loop.", "A while loop repeats while a condition is true."),
    ("Explain a while loop.", "A while loop repeats while a condition is true."),
    ("What does a while loop do?", "A while loop repeats while a condition is true."),

    # If statement
    ("What is an if statement?", "An if statement checks a condition."),
    ("Explain an if statement.", "An if statement checks a condition."),
    ("Define an if statement.", "An if statement checks a condition."),
    ("What does if do?", "An if statement checks a condition."),

    # Print
    ("What does print do?", "Print displays output."),
    ("What is print used for?", "Print displays output."),
    ("Explain print.", "Print displays output."),
    ("Why use print?", "Print displays output."),

    # Input
    ("What does input do?", "Input reads user input as a string."),
    ("What is input used for?", "Input reads user input as a string."),
    ("Explain input.", "Input reads user input as a string."),
    ("Why use input?", "Input reads user input as a string."),

    # Len
    ("What does len do?", "Len returns the number of items."),
    ("What is len used for?", "Len returns the number of items."),
    ("Explain len.", "Len returns the number of items."),
    ("What does len return?", "Len returns the number of items."),

    # Append
    ("What does append do?", "Append adds an item to a list."),
    ("Explain append.", "Append adds an item to a list."),
    ("What is append used for?", "Append adds an item to a list."),
    ("Why use append?", "Append adds an item to a list."),

    # Return
    ("What does return do?", "Return sends a value from a function."),
    ("Explain return.", "Return sends a value from a function."),
    ("What is return used for?", "Return sends a value from a function."),
    ("Why use return?", "Return sends a value from a function."),

    # Class
    ("What is a class?", "A class is a blueprint for objects."),
    ("Define a class.", "A class is a blueprint for objects."),
    ("Explain a class.", "A class is a blueprint for objects."),
    ("Why use classes?", "A class is a blueprint for objects."),

    # Object
    ("What is an object?", "An object is an instance of a class."),
    ("Define an object.", "An object is an instance of a class."),
    ("Explain an object.", "An object is an instance of a class."),
    ("What is a Python object?", "An object is an instance of a class."),

    # Module
    ("What is a module?", "A module contains Python code."),
    ("Define a module.", "A module contains Python code."),
    ("Explain a module.", "A module contains Python code."),
    ("What does a module contain?", "A module contains Python code."),

    # Import
    ("What does import do?", "Import makes module code available."),
    ("Explain import.", "Import makes module code available."),
    ("What is import used for?", "Import makes module code available."),
    ("Why use import?", "Import makes module code available."),

    # Exception
    ("What is an exception?", "An exception is an error during execution."),
    ("Define an exception.", "An exception is an error during execution."),
    ("Explain an exception.", "An exception is an error during execution."),
    ("What is a Python exception?", "An exception is an error during execution."),

    # Comment
    ("What is a comment?", "A comment is ignored by Python."),
    ("Define a comment.", "A comment is ignored by Python."),
    ("Explain a comment.", "A comment is ignored by Python."),
    ("How does Python handle comments?", "A comment is ignored by Python."),
]


# Unseen questions for testing only
TEST_PAIRS = [
    ("Can you explain variables?", "A variable stores a value."),
    ("What is meant by an integer?", "An integer is a whole number."),
    ("Tell me about strings.", "A string is a sequence of characters."),
    ("Describe a Python list.", "A list is an ordered mutable collection."),
    ("How does a dictionary work?", "A dictionary stores key-value pairs."),
    ("What is the purpose of a function?", "A function is a reusable block of code."),
    ("How does a loop work?", "A loop repeats a block of code."),
    ("How can I display output?", "Print displays output."),
    ("What is the purpose of a class?", "A class is a blueprint for objects."),
    ("Tell me about Python comments.", "A comment is ignored by Python."),
]


def sample(rng):
    q, a = rng.choice(PAIRS)
    return q, a, "custom"


if __name__ == "__main__":
    assert len(PAIRS) == 100
    assert len(TEST_PAIRS) == 10

    for q, a in PAIRS + TEST_PAIRS:
        text = q + "\n" + a + "\n"
        assert text.isascii()
        assert len(text) < 128

    training_questions = {q for q, a in PAIRS}
    assert all(q not in training_questions for q, a in TEST_PAIRS)

    print("Training pairs:", len(PAIRS))
    print("Test pairs:", len(TEST_PAIRS))
    print("Dataset validation passed.")