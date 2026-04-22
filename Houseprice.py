from sklearn.linear_model import LinearRegression
import numpy as np

# Input number of houses
n = int(input("Enter number of houses: "))

X = []
y = []

print("Enter details: Size(sqft), Bedrooms, Age, Price")

for i in range(n):
    size = float(input(f"House {i+1} Size: "))
    bedrooms = int(input(f"House {i+1} Bedrooms: "))
    age = float(input(f"House {i+1} Age: "))
    price = float(input(f"House {i+1} Price: "))
    
    X.append([size, bedrooms, age])  # Multiple features
    y.append(price)

# Convert to numpy arrays
X = np.array(X)
y = np.array(y)

# Create model
model = LinearRegression()

# Train model
model.fit(X, y)

# Coefficients
print("\nCoefficients:", model.coef_)
print("Intercept:", model.intercept_)

# Prediction
print("\nEnter new house details for prediction:")
size = float(input("Size: "))
bedrooms = int(input("Bedrooms: "))
age = float(input("Age: "))

predicted_price = model.predict([[size, bedrooms, age]])

print("Predicted House Price:", predicted_price[0])