num = int(input("Enter the number: "))
n = int(input("Enter number of powers: "))

for i in range(1, n + 1):
    print(num, "^", i, "=", num ** i)
