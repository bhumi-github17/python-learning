import numpy as np
# 1-D array
arr1 =np.array([1,2,3,4,5])
print(arr1.ndim)
print(arr1)
print(type(arr1))
print(arr1.shape)

arr2 =np.array([1,2,3,4,5])
print(arr2.reshape((1,5)))

# 2-D array
arr3 = np.array([[1,2,3,4,5], [2,3,4,5,6]])
print(arr3)
print(arr3.shape)

print(np.arange(0,10,2).reshape(5,1))

print(np.ones((3,4)))
print(np.zeros((2,5)))

#identity matrix
print(np.eye(4))
