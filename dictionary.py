# Q1. Student record
student = {"name": "Rahul", "age": 21, "course": "Python", "marks": 85}
print("1.", student)

# Q2. Highest marks
marks = {"Rahul": 85, "Amit": 72, "Priya": 93}
topper = max(marks, key=marks.get)
print("2. Topper:", topper, marks[topper])

# Q3. Average marks
print("3. Average:", round(sum(marks.values()) / len(marks), 2))

# Q4. Word frequency
words = {}
for w in "python is easy and python is fun".split():
    words[w] = words.get(w, 0) + 1
print("4.", words)

# Q5. Character frequency
chars = {}
for ch in "banana":
    chars[ch] = chars.get(ch, 0) + 1
print("5.", chars)

# Q6. Merge dictionaries
d1, d2 = {"a": 1, "b": 2}, {"b": 3, "c": 4}
print("6.", {**d1, **d2})

# Q7. Common keys
print("7.", d1.keys() & d2.keys())

# Q8. Sort by values
print("8.", dict(sorted(marks.items(), key=lambda x: x[1])))

# Q9. Phone book
phone = {}
phone["Rahul"] = "9000000001"          # add
phone["Amit"] = "9000000002"
phone["Rahul"] = "9000000003"          # update
phone.pop("Amit")                      # delete
print("9. Search Rahul:", phone.get("Rahul", "Not found"))

# Q10. Product inventory
stock = {"Pen": 50, "Book": 20}
stock["Bag"] = 10                      # add product
stock["Pen"] -= 5                      # sell
print("10.", stock)

# Q11. List of dictionaries
students = [
    {"name": "Rahul", "course": "Python"},
    {"name": "Amit", "course": "Java"},
    {"name": "Priya", "course": "Python"},
]
for s in students:
    print("11.", s["name"], "-", s["course"])

# Q12. Group students by course
groups = {}
for s in students:
    groups.setdefault(s["course"], []).append(s["name"])
print("12.", groups)