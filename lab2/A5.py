import pandas as pd
import math
import matplotlib.pyplot as plt

dfplot = pd.read_excel(r"C:\Users\Hi\OneDrive\Documents\notes or whatever\ML sem5\lab2\Lab_Session_Data_Lab03.xlsx",
                        sheet_name="marketing_campaign", usecols="I:J")

def minkowskii(a, b, p):
    mink = 0
    for i in range(len(a)):
        if (a[i] > b[i]):
            mink += (a[i] - b[i]) ** p
        else:
            mink += (b[i] - a[i]) ** p
    mink = math.pow(mink, 1 / p)   
    return mink

fv1 = dfplot.iloc[0].astype(int).tolist()
fv2 = dfplot.iloc[1].astype(int).tolist()
pval = []
dist = []

for i in range(1, 11):
    d = minkowskii(fv1, fv2, i)
    pval.append(i)
    dist.append(d)
    print("p =", i, "Distance =", d)

plt.plot(pval, dist, marker='o')
plt.show()
