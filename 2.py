import numpy as np 
import statistics 
import math
from scipy import stats

data=list(map(int,input("Enter the data:").split()))

print("============Using Statistics module  ==================")
#usingstadard deviation 
print("Mean:",statistics.mean(data))
print("Median:",statistics.median(data))
print("mode:",statistics.multimode(data))
print("Standard Deviation:",statistics.stdev(data))

#using math
print("=========== Math module ====================")
a=data[0]
print("square root function using math:",math.sqrt(a))
print("log function using math :",math.log(a))
print("power function using math:",math.pow(a,2))
print("factorial function using math:",math.factorial(a))
print("Ceil of a number using math:",math.ceil(a))
print("floor of a number using math:",math.floor(a))



#using numpy 
arr=np.array(data)
print("==============Using Numpy Module===================")
print("Mean using numpy:",np.mean(arr))
print("median using numpy:",np.median(arr))
print("standard devation using numpy:",np.std(arr))

#using scipy using stats
print("===============Using Scipy Module===================")
print("Mean using scipy :",stats.tmean(arr))
print("Mode using scipy:",stats.mode(arr))
print("variance  using scipy:",stats.tvar(arr))
      