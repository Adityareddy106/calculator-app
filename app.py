def add(a, b): return a + b
def sub(a, b): return a - b
def mul(a, b): return a * b
def div(a, b): return a / b

if __name__ == "__main__":
    print("Simple Calculator")
    a = float(input("Enter A: "))
    b = float(input("Enter B: "))
    op = input("Enter +, -, *, / : ")

    if op == "+": print(add(a, b))
    elif op == "-": print(sub(a, b))
    elif op == "*": print(mul(a, b))
    elif op == "/": print(div(a, b))
    else: print("Invalid Operation")
