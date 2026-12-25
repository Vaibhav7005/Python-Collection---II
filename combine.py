# Q1. Student marks management (List + Dictionary)
students = [{"name": "Rahul", "marks": [80, 75, 90]},
            {"name": "Priya", "marks": [95, 88, 91]}]
students.append({"name": "Amit", "marks": [60, 70, 65]})
for s in students:
    s["average"] = round(sum(s["marks"]) / len(s["marks"]), 2)
    print("1.", s["name"], s["average"])

# Q2. Remove duplicate student names (List + Set)
names = ["Rahul", "Amit", "Rahul", "Priya", "Amit"]
seen, unique = set(), []
for n in names:
    if n not in seen:
        seen.add(n)
        unique.append(n)
print("2.", unique)

# Q3. Product inventory (Dictionary + List)
inventory = {"Electronics": ["Mobile", "Headphone"], "Clothing": ["T-Shirt"]}
inventory["Clothing"].append("Jeans")
print("3.", inventory)

# Q4. Employee records (List + Dictionary)
employees = [{"id": 1, "name": "Neha", "dept": "HR"},
             {"id": 2, "name": "Karan", "dept": "IT"}]
print("4. IT:", [e["name"] for e in employees if e["dept"] == "IT"])

# Q5. Contact book (Dictionary)
contacts = {"Rahul": "9000000001"}
contacts["Priya"] = "9000000002"
for name, number in contacts.items():
    print("5.", name, number)

# Q6. Course enrollment (Set + Dictionary)
courses = {"Python": set(), "Java": set()}
for name, course in [("Rahul", "Python"), ("Amit", "Java"), ("Rahul", "Python")]:
    courses[course].add(name)          # a set ignores repeat enrollment
print("6.", courses)

# Q7. Shopping cart (List + Dictionary)
cart = []

def add_to_cart(name, price, qty=1):
    for item in cart:
        if item["name"] == name:
            item["qty"] += qty
            return
    cart.append({"name": name, "price": price, "qty": qty})

add_to_cart("Mobile", 12345)
add_to_cart("T-Shirt", 945, 2)
add_to_cart("T-Shirt", 945)
print("7.", cart)
print("   Total:", sum(i["price"] * i["qty"] for i in cart))

# Q8. Word frequency counter (Dictionary)
count = {}
for word in "The cat saw the other cat".lower().split():
    count[word] = count.get(word, 0) + 1
print("8.", count)

# Q9. Common subjects among students (Set)
subjects = [{"Maths", "Python", "SQL"}, {"Python", "SQL", "Java"}, {"SQL", "Python", "C++"}]
print("9.", set.intersection(*subjects))

# Q10. Student ranking (List + Dictionary)
ranking = sorted(students, key=lambda s: s["average"], reverse=True)
for rank, s in enumerate(ranking, start=1):
    print("10. Rank", rank, s["name"], s["average"])