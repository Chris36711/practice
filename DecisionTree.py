from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.metrics import accuracy_score
import numpy as np

# -------------------------------
# Dataset (Age, Salary)
# Target: Buy (0 = No, 1 = Yes)
# -------------------------------
X = [
    [25, 50000],
    [30, 60000],
    [45, 80000],
    [35, 65000],
    [22, 40000],
    [40, 70000],
    [28, 52000],
    [50, 90000]
]

y = [0, 1, 1, 1, 0, 1, 0, 1]

# Split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3)

# -------------------------------
# 1. Basic Decision Tree
# -------------------------------
basic_model = DecisionTreeClassifier()
basic_model.fit(X_train, y_train)

basic_pred = basic_model.predict(X_test)
print("Basic Accuracy:", accuracy_score(y_test, basic_pred))

# -------------------------------
# 2. Parameter Tuning (Safe CV)
# -------------------------------
params = {
    'criterion': ['gini', 'entropy'],
    'max_depth': [2, 3, None],
    'min_samples_split': [2, 3],
    'min_samples_leaf': [1, 2]
}

# Safe CV calculation
min_class_count = np.min(np.bincount(y_train))
cv_value = min(3, min_class_count) if min_class_count > 1 else 2

grid = GridSearchCV(DecisionTreeClassifier(), params, cv=cv_value)
grid.fit(X_train, y_train)

best_model = grid.best_estimator_
tuned_pred = best_model.predict(X_test)

print("Best Parameters:", grid.best_params_)
print("Tuned Accuracy:", accuracy_score(y_test, tuned_pred))

# -------------------------------
# Prediction
# -------------------------------
new_data = [[33, 62000]]  # Age=33, Salary=62000
prediction = best_model.predict(new_data)

print("\nPrediction for new data:", prediction[0])