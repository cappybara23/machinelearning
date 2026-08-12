import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df1 = pd.read_excel(r"C:\Users\Hi\OneDrive\Documents\notes or whatever\ML sem5\lab2\Lab_Session_Data_Lab03.xlsx",
                     sheet_name="marketing_campaign", usecols="I")

def mean(numbers):
    length = len(numbers)
    sum = 0
    for i in range(len(numbers)):
        sum += numbers[i]
    avg = sum / length
    return avg

def variance(numbers):
    avg = mean(numbers)
    length = len(numbers)
    var = 0
    for i in range(len(numbers)):
        var += (numbers[i] - avg) ** 2
    var = var / length
    return var

feature = df1.iloc[:, 0].tolist()

avg = mean(feature)
var = variance(feature)

print("Mean :", avg)
print("Variance :", var)

hist, bins = np.histogram(feature, bins=10)

print("Histogram Frequencies :", hist)
print("Histogram Bins :", bins)

plt.hist(feature, bins=10, edgecolor="black")
plt.show()
