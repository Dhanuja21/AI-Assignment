
import math

# Training data
weights = [150, 170, 140, 110, 120, 105]
widths = [7.0, 7.4, 6.8, 4.0, 3.8, 4.2]

fruits = ["Apple", "Apple", "Apple",
          "Banana", "Banana", "Banana"]

# KNN prediction
def predict(weight, width):

    distances = []

    for i in range(len(weights)):
        distance = math.sqrt(
            (weight - weights[i]) ** 2 +
            (width - widths[i]) ** 2
        )
        distances.append(distance)

    nearest = distances.index(min(distances))

    return fruits[nearest]


# Test predictions
print("Fruit Classification using KNN")

print("Prediction 1:", predict(160, 7.2))
print("Prediction 2:", predict(115, 3.9))
print("Prediction 3:", predict(135, 4.1))

# Get user input
weight = float(input("Enter fruit weight: "))
width = float(input("Enter fruit width: "))

result = predict(weight, width)

print("Predicted Fruit:", result)
