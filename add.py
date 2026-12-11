# src/main.py

def add_numbers(a, b):
    """
    This function takes two numbers as input and returns their sum.
    
    :param a: The first number.
    :param b: The second number.
    :return: The sum of the two numbers.
    """
    return a + b

# Example usage
if __name__ == "__main__":
    num1 = 5
    num2 = 3
    result = add_numbers(num1, num2)
    print(f"The sum of {num1} and {num2} is {result}")