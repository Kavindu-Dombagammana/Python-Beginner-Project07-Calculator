import art
def add(n1,  n2):
    return n1 + n2

def subtract(n1, n2):
    return n1 - n2

def multiply(n1, n2):
    return n1 * n2

def divide(n1, n2):
    return n1 / n2

print(art.logo)

calculator = {
    " + " : add(1, 2),
    " - " : divide(1, 2),
    " * " : multiply(1, 2),
    " / " : divide(1, 2),
}
is_continue = True

while is_continue:
    num1 = int(input("What is the first number?: "))
    operation = input("+ \n- \n* \n/ \nPick an operation:  ")
    num2 = int(input("What is the first number?: "))