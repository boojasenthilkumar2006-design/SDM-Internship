
# FIRST WEEK INTERNSHIP - 15 PYTHON PROGRAMS

# 1. Addition of two numbers
print("\n Program 1: Addition ")
a = 10
b = 20
print("Addition:", a + b)


# 2. Swap two variables
print("\n Program 2: Swap Variables ")
a = 10
b = 20
temp = a
a = b
b = temp
print("a =", a)
print("b =", b)


# 3. Simple Interest
print("\n Program 3: Simple Interest ")
p = 1000
r = 5
t = 2
si = (p * r * t) / 100
print("Simple Interest:", si)


# 4. Positive, Negative or Zero
print("\n Program 4: Positive or Negative ")
num = int(input("Enter a number: "))
if num > 0:
    print("Positive")
elif num < 0:
    print("Negative")
else:
    print("Zero")


# 5. Even or Odd
print("\n--- Program 5: Even or Odd ---")
num = int(input("Enter a number: "))
if num % 2 == 0:
    print("Even")
else:
    print("Odd")


# 6. Largest of three numbers
print("\n--- Program 6: Largest of Three ---")
a = 10
b = 25
c = 15
if a >= b and a >= c:
    print("Largest:", a)
elif b >= a and b >= c:
    print("Largest:", b)
else:
    print("Largest:", c)


# 7. Simple Calculator
print("\n--- Program 7: Calculator ---")
a = float(input("Enter first number: "))
b = float(input("Enter second number: "))
print("1. Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Division")
choice = int(input("Enter your choice: "))

if choice == 1:
    print("Result:", a + b)
elif choice == 2:
    print("Result:", a - b)
elif choice == 3:
    print("Result:", a * b)
elif choice == 4:
    if b != 0:
        print("Result:", a / b)
    else:
        print("Cannot divide by zero")
else:
    print("Invalid choice")


# 8. Print numbers from 1 to 10
print("\n--- Program 8: Numbers 1 to 10 ---")
for i in range(1, 11):
    print(i)


# 9. Multiplication Table
print("\n--- Program 9: Multiplication Table ---")
num = int(input("Enter a number: "))
for i in range(1, 11):
    print(num, "x", i, "=", num * i)


# 10. Sum of First N Natural Numbers
print("\n--- Program 10: Sum of Natural Numbers ---")
n = int(input("Enter a number: "))
total = 0
for i in range(1, n + 1):
    total = total + i
print("Sum:", total)


# 11. Factorial
print("\n--- Program 11: Factorial ---")
num = int(input("Enter a number: "))
fact = 1
for i in range(1, num + 1):
    fact = fact * i
print("Factorial:", fact)


# 12. Addition Using Function
print("\n--- Program 12: Addition Function ---")
def add(a, b):
    print("Addition:", a + b)

add(10, 20)


# 13. Even or Odd Using Function
print("\n--- Program 13: Even Odd Function ---")
def check_even_odd(num):
    if num % 2 == 0:
        print("Even")
    else:
        print("Odd")

check_even_odd(7)


# 14. Square Using Function
print("\n--- Program 14: Square Function ---")
def square(num):
    print("Square:", num * num)

square(5)


# 15. Fibonacci Series Using Function
print("\n--- Program 15: Fibonacci Series ---")
def fibonacci(n):
    a = 0
    b = 1
    for i in range(n):
        print(a, end=" ")
        a, b = b, a + b
    print()

fibonacci(10)

print("\nAll 15 programs completed!")
