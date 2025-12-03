
import math

def area_circulo(r): return math.pi * r*r
def area_rect(b,h): return b*h
def area_tri(b,h): return (b*h)/2

print("1) Círculo  2) Rectángulo  3) Triángulo")
op = input("Figura: ")
if op == "1":
    r=float(input("Radio: ")); print(area_circulo(r))
elif op == "2":
    b=float(input("Base: ")); h=float(input("Altura: ")); print(area_rect(b,h))
elif op == "3":
    b=float(input("Base: ")); h=float(input("Altura: ")); print(area_tri(b,h))
