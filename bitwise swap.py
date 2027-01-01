a = 10
b = 20

print(" a =", a, "b =", b)

a = a + b
b = a - b
a = a - b

print("Swap: a =", a, "b =", b)


x = 5
y = 8

print(" x =", x, "y =", y)

x = x ^ y
y = x ^ y
x = x ^ y

print("XOR Swap: x=", x, "y =", y)


number = 6
result = number << 1, number << 2, number << 3, number << 4

print("Doubling with left shift:", result)


n1 = -5
n2 = 10

if (n1 ^ n2) < 0:
    print("n1 and n2 are Different signs")
else:
    print("n1 and n2 are Same signs")


a = 20
b = 4
quotient = 0

while a >= b:
    a = a - b
    quotient = quotient + 1

print("Dividing without division:", quotient)