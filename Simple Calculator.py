num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))

sum_result = num1 + num2
diff_result = num1 - num2
prod_result = num1 * num2

print(f"Sum: {sum_result}")
print(f"Difference: {diff_result}")
print(f"Product: {prod_result}")

if num2 != 0:
    quot_result = num1 / num2
    print(f"Quotient: {quot_result}")
else:
    print("Quotient: 0.0")