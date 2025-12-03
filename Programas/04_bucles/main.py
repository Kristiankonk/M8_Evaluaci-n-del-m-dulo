
num = int(input("Tabla de: "))
for i in range(1, 11):
    print(f"{num} x {i} = {num * i}")
n = int(input("\nNúmero para factorial: "))
fact = 1
i = 1
while i <= n:
    fact *= i
    i += 1
print("Factorial:", fact)
