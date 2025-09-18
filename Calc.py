def basic_calculator():
    """
    A simple calculator program that performs basic arithmetic operations
    on two numbers based on user input.
    """
    
    print("=== Basic Calculator ===")
    print("Available operations: +, -, *, /")
    print("-" * 25)
    
    try:
        # Get user input
        num1 = float(input("Enter the first number: "))
        num2 = float(input("Enter the second number: "))
        operation = input("Enter the operation (+, -, *, /): ").strip()
        
        # Perform calculation based on operation
        if operation == '+':
            result = num1 + num2
            print(f"\n{num1} + {num2} = {result}")
            
        elif operation == '-':
            result = num1 - num2
            print(f"\n{num1} - {num2} = {result}")
            
        elif operation == '*':
            result = num1 * num2
            print(f"\n{num1} * {num2} = {result}")
            
        elif operation == '/':
            if num2 == 0:
                print("\nError: Division by zero is not allowed!")
            else:
                result = num1 / num2
                print(f"\n{num1} / {num2} = {result}")
                
        else:
            print(f"\nError: Invalid operation '{operation}'. Please use +, -, *, or /.")
            
    except ValueError:
        print("\nError: Please enter valid numbers!")
    except Exception as e:
        print(f"\nAn unexpected error occurred: {e}")

# Run the calculator
if __name__ == "__main__":
    basic_calculator()