# 1. Check Palindrome
text = "madam"
if text == text[::-1]:
    print("Palindrome")
else:
    print("Not a Palindrome")

# 2. Fibonacci Series
n = 10
a, b = 0, 1
for i in range(n):
    print(a, end=" ")
    a, b = b, a + b
print()

# 3. Check Prime Number
num = 17
is_prime = True
if num <= 1:
    is_prime = False
else:
    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            is_prime = False
            break
if is_prime:
    print("Prime Number")
else:
    print("Not a Prime Number")

# 4. Check Armstrong Number
num = 153
total = 0
temp = num
while temp > 0:
    digit = temp % 10
    total += digit ** 3
    temp //= 10
if total == num:
    print("Armstrong Number")
else:
    print("Not an Armstrong Number")

# 5. Count vowels in a string
text = "Programming"
count = 0
for ch in text.lower():
    if ch in "aeiou":
        count += 1
print("Vowels:", count)

# 6. Find the sum of digits
num = 1234
total = 0
while num > 0:
    total += num % 10
    num //= 10
print("Sum of digits:", total)
