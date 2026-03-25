# ─────────────────────────────────────────
#  OPERATIONS
# ─────────────────────────────────────────

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "❌ cannot divide by zero!"
    return a / b

# ─────────────────────────────────────────
#  MAIN
# ─────────────────────────────────────────

def calculator():
    print("\n===== CALCULATOR =====")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Exit")
    print("======================")

    while True:
        choice = input("enter choice (1-5): ")

        if choice == "5":
            print("goodbye!")
            break

        if choice not in ["1", "2", "3", "4"]:
            print("❌ invalid choice! enter 1-5")
            continue

        a = float(input("enter first number: "))
        b = float(input("enter second number: "))

        if choice == "1":
            print(f"Result: {a} + {b} = {add(a, b)}")
        elif choice == "2":
            print(f"Result: {a} - {b} = {subtract(a, b)}")
        elif choice == "3":
            print(f"Result: {a} * {b} = {multiply(a, b)}")
        elif choice == "4":
            print(f"Result: {a} / {b} = {divide(a, b)}")

calculator()

