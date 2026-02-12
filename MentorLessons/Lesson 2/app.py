#Task 1
numbers = [1,2,3,4]

total = 0

for i in numbers:
    total += i

print(total)

#Task 2
numbers = [10, 45, 3, 99, 23]

maks = numbers[0]

for i in numbers:
    if i > maks:
        maks = i

print(maks)

#Task 3
person = {
    "name": "Ali",
    "age": 25,
    "city": "Baku"
}

for key, value in person.items():
    if key == "age":
        print(value)
    else:
        print("Age yoxdur")
    

#Task 4
numbers = [1, 2, 3, 4, 5, 6]

cut = []

for i in numbers:
    if i % 2 == 0:
        cut.append(i)

print(cut)

#Task 5
numbers = [1, 2, 2, 3, 3, 3]

counts = {}

for num in numbers:
    if num in counts:
        counts[num] += 1
    else:
        counts[num] = 1
print(counts)

#Task 6
scores = {"Ali": 85, "Nigar": 92, "Tural": 78}

student = {}

higest_score = 0

for key, value in scores.items():
    if value > higest_score:
        higest_score = value
        student = {key:value}
print(student)

# Task 7
numbers = [1, 2, 2, 3, 4, 4, 5]
yeni_list = []

for i in numbers:
    if i not in yeni_list:
        yeni_list.append(i)

print(yeni_list)

#Task 8
names = ["Ali", "Nigar", "Tural"]
ages = [25, 22, 30]

users = {}

for i in range(3):
    users[names[i]] = ages[i]

print(users)
    
