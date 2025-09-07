try:
    num = int(input("Enter an integer: "))
    print(f"The number {num} is {'Even' if num % 2 == 0 else 'Odd'}.")
except ValueError:
    print("Please enter an integer.")
