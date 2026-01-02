import numpy as np

# numpy vectorized operation
arr1 = np.array([1,2,3,4,5])
arr2 = np.array([10,20,30,40,50])
print("addition:", arr1 + arr2)
print("subtraction:", arr1 - arr2)
print("multiplication:", arr1 * arr2)

# universal function
print(np.sqrt(arr1))
print(np.exp(arr2))
print(np.sin(arr2))
print(np.log(arr1))

# array slicing and indexing
twodarray = np.array([[1,2,3,4], [5,6,7,8]])
print("array :\n", twodarray)
print(twodarray[0][0])
print(twodarray[1:, 2:])

#modify array elements
twodarray[0,0]= 100
print(twodarray)

# statsitical concepts - Normalization
# to have a mean of 0 and standard deviation
data = np.array([1,2,3,4,5])
mean = np.mean(data)
median = np.median(data)
std_dev = np.std(data)
variance = np.var(data)
normalized_data = (data-mean) / std_dev
print("Mean:", mean)
print("Median:", median)
print("Standard Deviation:", std_dev)
print("Variance:", variance)
print("Normalized data:", normalized_data)

# logical operation
logical = np.array([10,20,30,40,50,60])
print(logical[logical>10])