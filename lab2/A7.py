import math
import numpy as np

##A7
a = [5, 6, 7, 8]
b = [1, 2, 3, 4]

def dp(a, b):
    product = 0
    for i in range(len(a)):
        product += a[i] * b[i]
    return product

product = dp(a, b)
print("Dot Product :-", product)

def en(a):
    norm = 0
    for i in range(len(a)):
        norm += a[i] ** 2
    norm = math.sqrt(norm)
    return norm

normA = en(a) 
normB = en(b)

print("Length of A :-", normA)
print("Length of B :-", normB)

dot_numpy = np.dot(a, b)
normA_numpy = np.linalg.norm(a)
normB_numpy = np.linalg.norm(b)

print("NumPy Dot Product :-", dot_numpy)
print("NumPy Length of A :-", normA_numpy)
print("NumPy Length of B :-", normB_numpy)

if product == dot_numpy:
    print("equal")
else:
    print("not equal")

if normA == normA_numpy:
    print("equal")
else:
    print("not equal")

if normB == normB_numpy:
    print("equal")
else:
    print("not equal")
