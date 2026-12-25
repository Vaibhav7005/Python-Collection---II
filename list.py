nums = [12, -5, 0, 45, 7, 12, 0, -9, 30]

# Q1. Largest number
largest = nums[0]
for n in nums:
    if n > largest:
        largest = n
print("1. Largest:", largest)

# Q2. Smallest number
smallest = nums[0]
for n in nums:
    if n < smallest:
        smallest = n
print("2. Smallest:", smallest)

# Q3. Sum and average
print("3. Sum:", sum(nums), "Average:", round(sum(nums) / len(nums), 2))

# Q4. Even and odd numbers
print("4. Even:", [n for n in nums if n % 2 == 0])
print("   Odd:", [n for n in nums if n % 2 != 0])

# Q5. Remove duplicates (keeps order)
unique = []
for n in nums:
    if n not in unique:
        unique.append(n)
print("5. Without duplicates:", unique)

# Q6. Second largest
print("6. Second largest:", sorted(set(nums))[-2])

# Q7. Reverse without reverse()
rev = []
for i in range(len(nums) - 1, -1, -1):
    rev.append(nums[i])
print("7. Reversed:", rev)

# Q8. Sort without sort() (bubble sort)
arr = nums.copy()
for i in range(len(arr) - 1):
    for j in range(len(arr) - 1 - i):
        if arr[j] > arr[j + 1]:
            arr[j], arr[j + 1] = arr[j + 1], arr[j]
print("8. Sorted:", arr)

# Q9. Frequency of each element
freq = {}
for n in nums:
    freq[n] = freq.get(n, 0) + 1
print("9. Frequency:", freq)

# Q10. Merge two lists
a, b = [1, 2, 3, 4], [3, 4, 5, 6]
print("10. Merged:", a + b)

# Q11. Common elements
print("11. Common:", [x for x in a if x in b])

# Q12. Positive and negative numbers (0 is neither)
print("12. Positive:", [n for n in nums if n > 0])
print("    Negative:", [n for n in nums if n < 0])

# Q13. Move zeros to the end
print("13. Zeros at end:", [n for n in nums if n != 0] + [0] * nums.count(0))

# Q14. Missing numbers in a sequence
seq = [1, 2, 4, 6, 9]
print("14. Missing:", [n for n in range(min(seq), max(seq) + 1) if n not in seq])

# Q15. Pairs with a given sum
values, target = [2, 7, 4, 5, 11, -2], 9
pairs = []
for i in range(len(values)):
    for j in range(i + 1, len(values)):
        if values[i] + values[j] == target:
            pairs.append((values[i], values[j]))
print("15. Pairs:", pairs)