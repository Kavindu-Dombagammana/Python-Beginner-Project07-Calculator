import  art
import os

def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")

def add(n1,  n2):
    return n1 + n2

def subtract(n1, n2):
    return n1 - n2

def multiply(n1, n2):
    return n1 * n2

def divide(n1, n2):
    return n1 / n2
def run_calculator():
    print(art.logo)
    num1 = 1
    num2 = 1
    calculator = {
        "+" : add,
        "-" : divide,
        "*" : multiply,
        "/" : divide,
    }

    num1 = float(input("What is the first number?: "))
    while True:
        previous_num = num1
        operation = input("+ \n- \n* \n/ \nPick an operation:  ")
        num2 = float(input("What is the first number?: "))

        operation_function = calculator[operation]

        result = operation_function(previous_num, num2)
        print(f"{previous_num} {operation} {num2} = {result}")

        user_choice = input(f"Type 'y' to continue calculating with {result}, or type 'n' to start a new calculation :").lower()
        if user_choice == "n":
            return
while True:
    clear_screen()
    run_calculator()