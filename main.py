for i in range(1,11):
    print(i)

number = int(input("Enter a number: "))
if number % 2 == 0:
    print(f"{number} is even.")
else:
    print(f"{number} is odd.")
def add(a,b):
    return a + b
result = add(5,3)
print(result)
for i in range(1,6):
    print(number, "x", i, "=", number * i)