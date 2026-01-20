#Data Manipulation II
#Review &warm-up
import numpy as np
#1. Create the array
my_array = np.arange(1,16)
#2.Show the inforrmation
print("Array:", my_array)
print("Shape:", my_array.shape)
print("Data Type:", my_array.dtype)
#Change the first element to 100 and the last element to 200
my_array[0] = 100
my_array[-1] = 200
print("Modified Array:", my_array)
#2. Working with 2D Arrays
import numpy as np
#1. Create the 2D array
my_2d_array =np.arange(1,13).reshape(3,4)
#2. Show the information
print("2D Array:\n", my_2d_array)
print("The element in the first row and second column:", my_2d_array[0,1])
print("Second row:", my_2d_array[1,:])
print("Third column:", my_2d_array[:,2])
#3. Reshaping & Flattening
import numpy as np

# Create 1 to 12 and reshape to (4, 3)
# 4 rows, 3 columns
arr = np.arange(1, 13).reshape(4, 3)

# Reshape the same array into (2, 6)
# 2 rows, 6 columns
arr_flat_rect = arr.reshape(2, 6)

# Flatten back to 1D
# This turns the table back into one long line
back_to_line = arr.flatten()
#4. Boolean Indexing (Filtering)
import numpy as np
array_1 = np.repeat(np.arange(1, 22), 2)
print("Original Array:", array_1)
#print elements greater than 10
filtered_array= array_1[array_1>10]
print("Elements greater than 10:", filtered_array)
#print elements that are even
even_elements=array_1[array_1%2==0]
print("Even elements:", even_elements)
#print all values less than 5 with 0
array_1[array_1<5]=0
print("Array with values less than 5 replaced by 0:", array_1)
#5. Mathematical Operations
import numpy as np
array_2= np.arange(2,11,+2)
print("Original Array:", array_2)
#Square each element
squared_array= array_2**2
print("Squared Array:", squared_array)
#Square root of each element
sqrt_array= np.sqrt(array_2)
print("Square Root Array:", sqrt_array)
#The mean and standard deviation
mean_value= np.mean(array_2)
std_deviation= np.std(array_2)
print("Mean:", mean_value)
print("Standard Deviation:", std_deviation)
#6. Aggregation with Axis
import numpy as np
#create a 2D with shape (3,3)
array_3= np.arange(1,10).reshape(3,3)
print("2D Array:\n", array_3)
#Sum of all elements
total_sum= np.sum(array_3)
#Sum of each row
row_sum= np.sum(array_3, axis=1)
#Sum of each column
col_sum= np.sum(array_3, axis=0)
#the mean of reach row
row_mean= np.mean(array_3, axis=1)
print("Sum of each column:", col_sum)
print("Sum of each row:", row_sum)
print("Total Sum:", total_sum)
print("Mean of each row:", row_mean)
#7. Small Real-Life Tasks
import numpy as np
scores= [55, 70, 85, 90, 40, 60]
print("Scores to many are>=60:", np.sum(np.array(scores)>=60))
#increase all scores bellow 60 by 100
scores_array= np.array(scores)
scores_array[scores_array<60] +=100
print("Adjusted Scores:", scores_array)
