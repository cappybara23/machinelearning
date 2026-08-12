import pandas as pd
import numpy as np
import time


def load_data():
    df = pd.read_excel("Lab Session Data.xlsx", sheet_name="IRCTC Stock Price")
    df["Date"] = pd.to_datetime(df["Date"])
    return df

def my_mean(data):
    total = 0
    for i in data:
        total += i
    return total / len(data)

def my_variance(data):
    mean = my_mean(data)
    total = 0
    for i in data:
        total += (i - mean) ** 2
    return total / len(data)

def mean_variance(df):
    price = df.iloc[:, 3]
    return np.mean(price), np.var(price), my_mean(price), my_variance(price)

def compare_time(df):
    price = df.iloc[:, 3]

    numpy_time = 0
    my_time = 0

    for i in range(10):
        start = time.time()
        np.mean(price)
        np.var(price)
        end = time.time()
        numpy_time += end - start

    for i in range(10):
        start = time.time()
        my_mean(price)
        my_variance(price)
        end = time.time()
        my_time += end - start

    return numpy_time/10, my_time/10

def wednesday_mean(df):
    days = df["Date"].dt.day_name()
    wed = df[days == "Wednesday"]
    return np.mean(wed.iloc[:, 3])

def april_mean(df):
    months = df["Date"].dt.month_name()
    april = df[months == "April"]
    return np.mean(april.iloc[:, 3])

def probability_loss(df):
    chg = df.iloc[:, 8]
    count = 0

    for i in chg:
        if i < 0:
            count += 1

    return count / len(chg)

def probability_profit_wednesday(df):
    days = df["Date"].dt.day_name()
    wed = df[days == "Wednesday"]

    chg = wed.iloc[:, 8]
    count = 0

    for i in chg:
        if i > 0:
            count += 1

    return count / len(chg)




df = load_data()

np_mean, np_var, my_mean_val, my_var_val = mean_variance(df)
numpy_time, my_time = compare_time(df)
wed_mean = wednesday_mean(df)
apr_mean = april_mean(df)
loss_prob = probability_loss(df)
profit_wed = probability_profit_wednesday(df)

print("Mean using numpy:", np_mean)
print("Variance using numpy:", np_var)
print("Mean using my function:", my_mean_val)
print("Variance using my function:", my_var_val)

print("Average time using numpy:", numpy_time)
print("Average time using my function:", my_time)

print("Wednesday mean:", wed_mean)
print("April mean:", apr_mean)

print("Probability of loss:", loss_prob)
print("Probability of profit on Wednesday:", profit_wed)
