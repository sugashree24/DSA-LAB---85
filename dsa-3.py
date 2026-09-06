import array

# Create an array
arr = array.array('i', [1, 2, 3])
print("Original array:", arr)

# Append a new item 4 at the end
arr.append(4)
print("After append:", arr)

# Insert new element 5 at index position 2
arr.insert(2, 5)
print("After insertion:", arr)

# Remove the element at the end
arr.pop()
print("After pop:", arr)

# Remove the item 2
arr.remove(2)
print("After remove:", arr)

# Return the index position of value 3
print("Index of 3:", arr.index(3))

# Return the index position of value 5
print("Index of 5:", arr.index(5))

# Reverse the array
arr.reverse()
print("Reversed array:", arr)
