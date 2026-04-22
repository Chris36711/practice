from sklearn.linear_model import LinearRegression
import numpy as np
import matplotlib.pyplot as plt

# Input
n = int(input("Enter number of data points: "))

X = []
y = []

print("Enter X and Y values:")
for i in range(n):
    xi = float(input(f"X[{i}]: "))
    yi = float(input(f"Y[{i}]: "))
    X.append([xi])   # NOTE: 2D format required
    y.append(yi)

# Convert to numpy arrays
X = np.array(X)
y = np.array(y)

# Create model
model = LinearRegression()

# Train model
model.fit(X, y)

# Get coefficients
slope = model.coef_[0]
intercept = model.intercept_

print("\nRegression Line: y =", intercept, "+", slope, "* x")

# Predictions
y_pred = model.predict(X)

# Plot
plt.scatter(X, y, label="Actual Data")
plt.plot(X, y_pred, label="Regression Line")
plt.xlabel("X")
plt.ylabel("Y")
plt.title("Simple Linear Regression (sklearn)")
plt.legend()
plt.show()