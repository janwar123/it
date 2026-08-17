from sklearn.naive_bayes import GaussianNB

# Training data
X = [
    [1, 20],
    [2, 21],
    [3, 22],
    [8, 35],
    [9, 36],
    [10, 37]
]

# Classes
y = [
    0, 0, 0,
    1, 1, 1
]

# Create the Naive Bayes classifier
model = GaussianNB()

# Train the model
model.fit(X, y)

# Test data
test_data = [[4, 23]]

# Predict the class
prediction = model.predict(test_data)

print("Predicted Class:", prediction[0])