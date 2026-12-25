a = [1, 2, 2, 3, 4]
b = [3, 4, 4, 5, 6]

# Q1. Remove duplicates from a list
print("1. Unique:", list(set(a)))

# Q2. Common elements
print("2. Common:", set(a) & set(b))

# Q3. Unique elements (in only one of the lists)
print("3. Unique to one list:", set(a) ^ set(b))

# Q4. In first but not in second
print("4. Only in first:", set(a) - set(b))

# Q5. Subset check
print("5. Is subset:", {1, 2}.issubset(set(a)))

python_course = {"Rahul", "Amit", "Priya"}
java_course = {"Priya", "Sneha", "Amit"}

# Q6. Students in either course
print("6. Either:", python_course | java_course)

# Q7. Students in both courses
print("7. Both:", python_course & java_course)

# Q8. Unique characters in a string
print("8. Unique characters:", set("programming"))

# Q9. Same unique characters
print("9. Same characters:", set("listen") == set("silent"))