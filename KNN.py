from sklearn.neighbors import KNeighborsClassifier

# Number of data points
n = int(input("Enter number of data points: "))

X = []
y = []

print("\nEnter features and label separately:")

for i in range(n):
    f1, f2 = map(float, input(f"Enter Feature1 Feature2 for Data {i+1}: ").split())
    label = int(input(f"Enter Label (0/1) for Data {i+1}: "))
    
    X.append([f1, f2])
    y.append(label)

# Enter K value
k = int(input("\nEnter value of K: "))

# Create model
model = KNeighborsClassifier(n_neighbors=k)

# Train
model.fit(X, y)

# New data point
f1, f2 = map(float, input("\nEnter new data point (Feature1 Feature2): ").split())

prediction = model.predict([[f1, f2]])

print("\nPredicted Class:", prediction[0])