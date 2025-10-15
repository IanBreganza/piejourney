# Integers and floats

num  = 3.14
print(type(num))

# arithmetic operations
# addition 3 + 2
# subtraction 3 - 2
# multiplication 3 * 2
# division 3 / 2
# exponent 3 ** 2
# modulus (remainder) 3 % 2
# floor division 3 // 2

print(3 + 2)
print(3 - 2)
print(3 * 2)
print(3 / 2)
print(3 ** 2)
print(3 % 2)
print(3 // 2)

print("==============================")

num1 = 34
num2 = 25
num3 = num1 % num2
if num3 == 0:
    print(f"{num1} is divisible by {num2}")
else:
    print(f"{num1} is not divisible by {num2}")

print("==============================")

num4 = 69

if num4 % 2 == 0:
    print(f"{num4} is even")
else:
    print(f"{num4} is odd")

print("==============================")

num5 = 5

num5 += 3

print(num5)

print(round(3.14159, 2))
print(round(3.14159, 0))

print(num5 > 3)

print("==============================")

num6 = 100
num7 = 200

# num6 = int(num6)
# num7 = int(num7)

num6 = str(num6)
num7 = str(num7)

print(num6 + num7)