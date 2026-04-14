# -------------------------------
# LISTS (Session 3)
# -------------------------------

courses = [
    "Introduction to Programming",
    "Calculus I",
    "Physics I",
    "Biology I",
    "Microeconomics"
]

print("Original list:")
print(courses)

# Sorted (A-Z)
print("\nSorted list (A-Z):")
print(sorted(courses))

# Sorted (Z-A)
print("\nSorted list (Z-A):")
print(sorted(courses, reverse=True))

# Reverse list
courses.reverse()
print("\nReversed list:")
print(courses)

# Reverse again
courses.reverse()
print("\nOriginal again:")
print(courses)

# Sort permanently
courses.sort()
print("\nSorted permanently:")
print(courses)

# Sort reverse permanently
courses.sort(reverse=True)
print("\nReverse sorted permanently:")
print(courses)

# -------------------------------
# ADD / REPLACE
# -------------------------------

courses[0] = "Chemistry I"
print("\nAfter replacing first course:")
print(courses)

courses.insert(0, "History I")
courses.insert(2, "Psychology I")
courses.append("English Composition I")

print("\nAfter adding courses:")
print(courses)

# Remove courses
removed1 = courses.pop()
removed2 = courses.pop()

print("\nRemoved courses:")
print(removed1, removed2)

print("\nRemaining courses:")
print(courses)

# -------------------------------
# TUPLES + LOOP
# -------------------------------

course_list = [
    (1, "Intro to Programming"),
    (2, "Calculus I"),
    (3, "Physics I")
]

names = []

for course in course_list:
    names.append(course[1])

print("\nCourse names from tuples:")
print(names)

# -------------------------------
# SESSION 4 (IF + LOOP)
# -------------------------------

departments = [
    (1, "Computer Science"),
    (2, "Mathematics"),
    (3, "Physics")
]

while True:
    user = input("\nEnter course ID (0 to quit): ")

    if user == "0":
        print("Exiting program")
        break

    found = False

    for d in departments:
        if int(user) == d[0]:
            print(f"Course ID {user} is in {d[1]} department")
            found = True
            break

    if not found:
        print("Course not found")
        1