import pandas as pd

# Input
n = int(input("Enter number of rows: "))

data = []

for i in range(n):
    x = float(input(f"Enter X[{i}]: "))
    y = float(input(f"Enter Y[{i}]: "))
    data.append([x, y])

# Create DataFrame
df = pd.DataFrame(data, columns=["X", "Y"])

# Display DataFrame
print("\nDataFrame:")
print(df)

# Basic operations
print("\nMean of X:", df["X"].mean())
print("Mean of Y:", df["Y"].mean())

print("\nSum of X:", df["X"].sum())
print("Sum of Y:", df["Y"].sum())

print("\nDescription:")
print(df.describe())



print("====================================================================")

import matplotlib.pyplot as plt

# Input
n = int(input("Enter number of points: "))

x = []
y = []

print("Enter X and Y values:")
for i in range(n):
    xi = float(input(f"X[{i}]: "))
    yi = float(input(f"Y[{i}]: "))
    x.append(xi)
    y.append(yi)

# Plot
plt.plot(x, y, marker='o')
plt.xlabel("X values")
plt.ylabel("Y values")
plt.title("Line Plot")
plt.grid()

plt.show()