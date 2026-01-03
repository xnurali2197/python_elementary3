# 1
a = input("Enter first word: ")
b = input("Enter second word: ")
print(sorted(a) == sorted(b))

# 2
import math
a = float(input("a: "))
b = float(input("b: "))
c = float(input("c: "))
d = b*b - 4*a*c
if d < 0:
    print("No real roots")
elif d == 0:
    print(-b / (2*a))
else:
    print((-b + math.sqrt(d)) / (2*a), (-b - math.sqrt(d)) / (2*a))

# 3
A = [list(map(int, input().split())) for _ in range(3)]
B = [list(map(int, input().split())) for _ in range(3)]
C = [[A[i][j] + B[i][j] for j in range(3)] for i in range(3)]
for row in C:
    print(row)

# 4
text = input("Enter text: ")
shift = int(input("Shift: "))
result = ""
for ch in text:
    if ch.isalpha():
        base = ord('a') if ch.islower() else ord('A')
        result += chr((ord(ch) - base + shift) % 26 + base)
    else:
        result += ch
print(result)

# 5
import random
target = random.randint(1, 100)
while True:
    guess = int(input("Guess: "))
    if guess > target:
        print("Lower")
    elif guess < target:
        print("Higher")
    else:
        print("Correct")
        break
