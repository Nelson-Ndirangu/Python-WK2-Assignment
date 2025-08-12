# An empty python list
my_list = []

# A list appended values 10, 20,30,40.
my_list.append(10)
my_list.append(20)
my_list.append(30)  
my_list.append(40)

# Print the list
print(my_list)

# Insertig value 15 at the second position
my_list.insert(1, 15)

# Print the list after insertion
print(my_list)

# Extending my_list with another list [50, 60,70]
my_list.extend([50, 60, 70])

# Print the list after extending    
print(my_list)

# Removing the last element from the list
my_list.pop()

# Print the list after popping the last element 
print(my_list)

# Sorting the list in ascending order
my_list.sort()

# Print the sorted list     
print(my_list)

# Find and print the index of value 30 in the list
index_of_30 = my_list.index(30) 
print("Index of 30:", index_of_30)