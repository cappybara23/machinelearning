import pandas as pd
import numpy as np
import math

df = pd.read_excel(r"C:\Users\Hi\OneDrive\Documents\notes or whatever\ML sem5\lab2\Lab_Session_Data_Lab03.xlsx",
                       sheet_name="marketing_campaign")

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

def standarddeviation(numbers):
    var = variance(numbers)
    sd = math.sqrt(var)
    return sd

df_numeric = df.select_dtypes(include=['number'])

mean_numpy = np.mean(df_numeric, axis=0)
std_numpy = np.std(df_numeric, axis=0)
meann = []
stdd = []

for column in df_numeric.columns:
    values = df_numeric[column].tolist()
    meann.append(mean(values))
    stdd.append(standarddeviation(values))

print("Mean using my function :-", meann)
print("Mean using NumPy :-", mean_numpy)
print("Standard Deviation using my function :-", stdd)
print("Standard Deviation using NumPy :-", std_numpy)

if meann == list(mean_numpy):
    print("equal")
else:
    print("not equal")

if stdd == list(std_numpy):
    print("equal")
else:
    print("not equal")
