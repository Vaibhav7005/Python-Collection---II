t = (10, 20, 30, 20, 40, 20)

# Q1. Maximum and minimum
print("1. Max:", max(t), "Min:", min(t))

# Q2. Count occurrences
print("2. 20 appears", t.count(20), "times")

# Q3. Index of an element
item = 30
print("3. Index of 30:", t.index(item) if item in t else "Not found")

# Q4. Convert to list and update
lst = list(t)
lst[0] = 99
print("4. Updated:", tuple(lst))

# Q5. Common elements
a, b = (1, 2, 3, 4), (3, 4, 5, 6)
print("5. Common:", tuple(x for x in a if x in b))

# Q6. Concatenate
print("6. Joined:", a + b)

# Q7. Remove duplicates using a set (order may change)
print("7. Unique:", tuple(set(t)))

# Q8. Sum of elements
print("8. Sum:", sum(t))