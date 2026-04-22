import numpy as np
import statistics

# Take input from user
data = list(map(int, input("Enter numbers separated by space: ").split()))

# Mean
mean = np.mean(data)

# Median
median = np.median(data)

# Mode
try:
    mode = statistics.mode(data)
except statistics.StatisticsError:
    mode = "No unique mode"

print("Mean:", mean)
print("Median:", median)
print("Mode:", mode)