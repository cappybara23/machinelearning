import random
import math

def euclidean(a, b):
    euc = 0
    for i in range(len(a)):
        if (a[i] > b[i]):
            euc += (a[i] - b[i]) ** 2
        else:
            euc += (b[i] - a[i]) ** 2
    euc = math.sqrt(euc)
    return euc

def create_datapts():
    datapts = []
    for i in range(1000):
        for j in range(1000):
            datapts.append([random.random() * 100, random.random() * 100])
    return datapts

def k_means(datapts,k):
    centroids = random.sample(datapts, k)
    while True:
        clusters = [[] for _ in range(k)]
        for pt in datapts:
            distances = [euclidean(pt, centroid) for centroid in centroids]
            closest_centroid_index = distances.index(min(distances))
            clusters[closest_centroid_index].append(pt)
        updated_centroids = []
        for cluster in clusters:
        