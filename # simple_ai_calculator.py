# simple_ai_calculator.py
# Simple AI-style calculator using basic NLP and rule-based logic

def clean_input(user_input):
    """
    Converts simple word-based maths into symbols.
    Example: '5 plus 3' -> '5 + 3'
    """
    text = user_input.lower().strip()

    replacements = {
        "plus": "+",
        "add": "+",
        "minus": "-",
        "subtract": "-",
        "times": "*",
        "multiply": "*",
        "multiplied by": "*",
        "divide": "/",
        "divided by": "/",
        "over": "/"
    }

    for word, symbol in replacements.items():
        text = text.replace(word, symbol)

    return text


def calculate(expression):
    """
    Safely evaluates basic maths expressions.
    """
    allowed_characters = "0123456789+-*/(). "

    for char in expression:
        if char not in allowed_characters:
            return "Invalid input. Please use numbers and basic operators only."

    try:
        result = eval(expression)
        return result
    except ZeroDivisionError:
        return "Error: Cannot divide by zero."
    except:
        return "Invalid calculation. Please try again."


def main():
    print("=================================")
    print("        Simple AI Calculator      ")
    print("=================================")
    print("You can type calculations like:")
    print("  5 + 3")
    print("  10 minus 4")
    print("  6 times 7")
    print("  20 divided by 5")
    print("Type 'exit' to quit.")
    print("---------------------------------")

    while True:
        user_input = input("Enter calculation: ")

        if user_input.lower().strip() == "exit":
            print("Calculator closed. Goodbye!")
            break

        expression = clean_input(user_input)
        result = calculate(expression)

        print("Result:", result)
        print("---------------------------------")


if __name__ == "__main__":
    main()