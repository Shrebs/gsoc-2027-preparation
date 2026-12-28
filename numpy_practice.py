import numpy as np



# Calculations using NumPy functions-------------------------------------------------
scores = np.array([85, 90, 75, 60, 95])

print(scores)
print(type(scores))

print(f"Mean: {np.mean(scores)}")
print(f"Maximum: {np.max(scores)}")
print(f"Minimum: {np.min(scores)}")
print(f"Sum: {np.sum(scores)}") 



# Example with temperatures
temperatures = np.array([28, 30, 32, 29, 35, 31, 27])
print(f"Mean Temperature: {np.mean(temperatures)}")
print(f"Maximum Temperature: {np.max(temperatures)}")
print(f"Minimum Temperature: {np.min(temperatures)}")
print(f"Total of all Temperatures: {np.sum(temperatures)}")   



# Array operations-------------------------------------------------------------------

marks = np.array([70, 80, 90, 60, 85])
# Adding 5 marks to each score
print(f"Updated Marks: {marks + 5}")
# multiplying each score by 2
print(f"Updated Marks: {marks * 2}")
# Finding students who scored above 75
print(f"Students who scored above 75: {marks > 75}")


sales = np.array([1200, 1500, 900, 2000, 1800, 1100])
# Average sales
print(f"Average Sales: {np.mean(sales)}")
# Highest sales
print(f"Highest Sales: {np.max(sales)}")
# Lowest sales
print(f"Lowest Sales: {np.min(sales)}")
# Sales greater than 1400
print(f"Sales greater than 1400: {sales[sales > 1400]}")



# Numpy Slicing --------------------------------------------------------------------------

num = np.array([10, 20, 30, 40, 50])

print(f"Array after slicing: {num[1:4]}")



# reshaping arrays--------------------------------------------------------------------------

n = np.array([1, 2, 3, 4, 5, 6])

matrix = n.reshape(2,3)
print(f"After reshaping: \n{matrix}")

matrix = n.reshape(3,2)
print(f"After reshaping: \n{matrix}")



# Indexing and Transposing Arrays--------------------------------------------------------

data = np.array([10, 20, 30, 40, 50, 60])

print(data[2])
print(data[3:6])
print(data[:4])
print(data[2:])

# Transpose of the reshaped array
data = data.reshape(2,3)
print(data)
print(data.T)