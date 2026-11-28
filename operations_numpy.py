import numpy as np

original_array = np.linspace(0, 9, 10, dtype=int)
print("ORiginal array:", original_array)

new_array = np.where(original_array % 2 !=0, -1, original_array)
print("new array", new_array)
two_dimensional_array = original_array.reshape(2, 5)
print("2D array")
print(two_dimensional_array)

total = 0

for number in original_array:
    if number % 2 == 0:
        total += number
print("sum of even numbers:", total)