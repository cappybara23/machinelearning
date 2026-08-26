import pandas as pd
from math import log, sqrt
from collections import Counter
from sklearn.model_selection import train_test_split


# -----------------------------------
# Load dataset
# -----------------------------------

def load_data(filepath):
    df = pd.read_csv(filepath)

    texts = df["Doc"].values
    labels = df["Label"].map({
        "Fact": 0,
        "Non-Fact": 1
    }).values

    return texts, labels


# -----------------------------------
# TF-IDF
# -----------------------------------

def calculate_tf(text):
    words = text.lower().split()

    tf = {}

    for word in words:
        if word in tf:
            tf[word] += 1
        else:
            tf[word] = 1

    total_words = len(words)

    for word in tf:
        tf[word] = tf[word] / total_words

    return tf


def calculate_idf(documents):
    idf = {}
    total_documents = len(documents)

    vocabulary = set()

    for document in documents:
        words = set(document.lower().split())
        vocabulary.update(words)

    for word in vocabulary:

        document_count = 0

        for document in documents:
            words = set(document.lower().split())

            if word in words:
                document_count += 1

        idf[word] = log(total_documents / document_count)

    return idf


def tfidf_vectors(documents, idf):
    vectors = []

    vocabulary = list(idf.keys())

    for document in documents:

        tf = calculate_tf(document)

        vector = []

        for word in vocabulary:

            if word in tf:
                value = tf[word] * idf[word]
            else:
                value = 0

            vector.append(value)

        vectors.append(vector)

    return vectors, vocabulary


# -----------------------------------
# Euclidean distance
# -----------------------------------

def euclidean_distance(a, b):

    total = 0

    for i in range(len(a)):
        total += (a[i] - b[i]) ** 2

    return sqrt(total)


# -----------------------------------
# Weighted KNN
# weight = 1 / distance
# -----------------------------------

def knn(X_train, y_train, test_point, k):

    distances = []

    for i in range(len(X_train)):

        distance = euclidean_distance(
            X_train[i],
            test_point
        )

        if distance == 0:
            return y_train[i]

        weight = 1 / distance

        distances.append(
            (weight, y_train[i])
        )

    # Higher weight = closer point
    distances.sort(reverse=True)

    neighbors = distances[:k]

    membercount = {}

    for weight, label in neighbors:

        if label in membercount:
            membercount[label] += weight
        else:
            membercount[label] = weight

    prediction = max(
        membercount,
        key=membercount.get
    )

    return prediction


# -----------------------------------
# Main
# -----------------------------------

def main():

    filepath = "Fact-NonFact_dataset1300.csv"

    texts, labels = load_data(filepath)

    print("Total documents:", len(texts))


    # -----------------------------------
    # Train / Test split
    # -----------------------------------

    X_train_text, X_test_text, y_train, y_test = train_test_split(
        texts,
        labels,
        test_size=0.3,
        random_state=42,
        stratify=labels
    )


    # -----------------------------------
    # TF-IDF
    # -----------------------------------

    idf = calculate_idf(X_train_text)

    X_train, vocabulary = tfidf_vectors(
        X_train_text,
        idf
    )

    X_test, _ = tfidf_vectors(
        X_test_text,
        idf
    )

    print("Number of features:", len(vocabulary))
    print("Training documents:", len(X_train))
    print("Testing documents:", len(X_test))


    # -----------------------------------
    # KNN predictions
    # -----------------------------------

    k = 5

    predictions = []

    for test_point in X_test:

        prediction = knn(
            X_train,
            y_train,
            test_point,
            k
        )

        predictions.append(prediction)


    # -----------------------------------
    # Accuracy
    # -----------------------------------

    correct = 0

    for i in range(len(y_test)):

        if predictions[i] == y_test[i]:
            correct += 1

    accuracy = correct / len(y_test)

    print("K =", k)
    print("Accuracy:", accuracy)


if __name__ == "__main__":
    main()