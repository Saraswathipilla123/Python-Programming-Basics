
# Python Basic Programs

# 1. Print Hello World
print("Hello, World!")

# 2. Add two numbers
a = 10
b = 20
print("Sum:", a + b)

# 3. Check Even or Odd
num = 7

if num % 2 == 0:
    print("Even Number")
else:
    print("Odd Number")

# 4. Find the largest number
a = 15
b = 25
print("Largest:", max(a, b))

# 5. Factorial of a number
num = 5
fact = 1

for i in range(1, num + 1):
    fact *= i

print("Factorial:", fact)

# 6. Reverse a string
text = "Python"
print("Reversed:", text[::-1])
