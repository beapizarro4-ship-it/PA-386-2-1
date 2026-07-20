import numpy as np

# create an array and set data type to 32-bit int
arr_int = np.array([1, 2, 3, 4, 5], dtype='int32')
print("Numpy Array:", arr_int)
print("Numpy Data type:", arr_int.dtype)

# create array of 64-bit floats
arr_float = np.array([1.5, 2.5, 3.5, 4.5, 5.5], dtype='float64')
print("\nNumpy Float Array:", arr_float)
print("Numpy Float Data type:", arr_float.dtype)

# one dimensional Numpy array
arr_1d = np.array([1, 2, 3, 4, 5])
print("\n One-dimensional array:", arr_1d)

# Create two NumPy arrays, arr1 and arr2, with any value of your choice. 
arr1 = np.array([10, 20, 30, 40])
arr2 = np.array([2, 4, 6, 8])

# Perform element-wise addition, subtraction, multiplication, and division between these arrays and print the results.
print("\nTask 3 — element-wise operations")
print("Addition:", arr1 + arr2)
print("Subtraction:", arr1 - arr2)
print("Multiplication:", arr1 * arr2)
print("Division:", arr1 / arr2)

# Dot product = multiply each pair, then add up all the results.
dot_result = np.dot(arr1, arr2)
print("\nDot product:", dot_result)


# Use NumPy to calculate statistical functions (mean, median, standard deviation) of arr1.
print("\nStatistics for arr1")
# mean = average
print("Mean:", np.mean(arr1))
# median = middle value when sorted
print("Median:", np.median(arr1))
# standard deviation = how spread out the values are from the mean
print("Standard deviation:", np.std(arr1))
