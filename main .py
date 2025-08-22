# Simple Bitwise Operations Demo

def show_binary(num):
    return bin(num)[2:]  # remove "0b"

def menu():
    print("\n==== BITWISE OPERATIONS ====")
    print("1. AND (&)")
    print("2. OR (|)")
    print("3. XOR (^)")
    print("4. NOT (~)")
    print("5. Left Shift (<<)")
    print("6. Right Shift (>>)")
    print("0. Exit")

def main():
    print("=== Welcome to Bitwise Operations Demo ===")

    a = int(input("Enter first integer: "))
    b = int(input("Enter second integer: "))

    print(f"\nFirst number: {a} (binary: {show_binary(a)})")
    print(f"Second number: {b} (binary: {show_binary(b)})")

    while True:
        menu()
        choice = input("Choose an option: ")

        if choice == "1":
            result = a & b
            print(f"\nResult: {a} & {b} = {result} (binary: {show_binary(result)})")

        elif choice == "2":
            result = a | b
            print(f"\nResult: {a} | {b} = {result} (binary: {show_binary(result)})")

        elif choice == "3":
            result = a ^ b
            print(f"\nResult: {a} ^ {b} = {result} (binary: {show_binary(result)})")

        elif choice == "4":
            print(f"\nResult: ~{a} = {~a} (binary: {show_binary(~a)})")
            print(f"Result: ~{b} = {~b} (binary: {show_binary(~b)})")

        elif choice == "5":
            n = int(input("Enter shift amount: "))
            print(f"\nResult: {a} << {n} = {a << n} (binary: {show_binary(a << n)})")
            print(f"Result: {b} << {n} = {b << n} (binary: {show_binary(b << n)})")

        elif choice == "6":
            n = int(input("Enter shift amount: "))
            print(f"\nResult: {a} >> {n} = {a >> n} (binary: {show_binary(a >> n)})")
            print(f"Result: {b} >> {n} = {b >> n} (binary: {show_binary(b >> n)})")

        elif choice == "0":
            print("\nGoodbye 👋")
            break
        else:
            print("⚠ Invalid choice, please try again!")

if __name__ == "__main__":
    main()
