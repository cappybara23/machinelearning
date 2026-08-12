import math

##A4
a = [5, 6, 7, 8]
b = [1, 2, 3, 4]

def euclidean(a, b):
    euc = 0
    for i in range(len(a)):
        if (a[i] > b[i]):
            euc += (a[i] - b[i]) ** 2
        else:
            euc += (b[i] - a[i]) ** 2
    euc = math.sqrt(euc)
    return euc

euc = euclidean(a, b)
print("Eucledian value will be :- ", euc)

def minkowskii(a, b, p):
    mink = 0
    for i in range(len(a)):
        if (a[i] > b[i]):
            mink += (a[i] - b[i]) ** p
        else:
            mink += (b[i] - a[i]) ** p
    mink = math.pow(mink, 1 / p)
    return mink

p = int(input("Enter p value :- "))
mink = minkowskii(a, b, p)
print("minkowskii value will be :- ", mink)

def manhattan(a, b):
    man = 0
    for i in range(len(a)):
        if (a[i] > b[i]):
            man += (a[i] - b[i])
        else:
            man += (b[i] - a[i])
    return man

man = manhattan(a, b)
print("Manhattan value will be :- ", man)
