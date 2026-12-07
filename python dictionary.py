
# PYTHON INTERNSHIP - TASK 2
# Lists, Tuples, Sets and Dictionaries
# Total: 10 Programs


# 1. Create and display a list
print("\n--- Program 1: Create a List ---")

fruits = ["Apple", "Banana", "Mango", "Orange"]

print("Fruits:", fruits)
print("First fruit:", fruits[0])
print("Second fruit:", fruits[1])


# 2. Add and remove elements from a list
print("\n--- Program 2: Add and Remove List Elements ---")

numbers = [10, 20, 30, 40]

numbers.append(50)
print("After adding:", numbers)

numbers.remove(20)
print("After removing:", numbers)


# 3. Create and access a tuple
print("\n--- Program 3: Create a Tuple ---")

colors = ("Red", "Green", "Blue")

print("Colors:", colors)
print("First color:", colors[0])
print("Total colors:", len(colors))


# 4. Tuple unpacking
print("\n--- Program 4: Tuple Unpacking ---")

student = ("Arun", 21, "AI")

name, age, department = student

print("Name:", name)
print("Age:", age)
print("Department:", department)


# 5. Create a set
print("\n--- Program 5: Create a Set ---")

numbers = {10, 20, 30, 20, 10}

print("Set:", numbers)
print("Number of elements:", len(numbers))


# 6. Add and remove elements from a set
print("\n--- Program 6: Add and Remove Set Elements ---")

fruits = {"Apple", "Banana", "Mango"}

fruits.add("Orange")
print("After adding:", fruits)

fruits.remove("Banana")
print("After removing:", fruits)


# 7. Set union and intersection
print("\n--- Program 7: Union and Intersection ---")

A = {1, 2, 3, 4}
B = {3, 4, 5, 6}

print("Union:", A | B)
print("Intersection:", A & B)


# 8. Create and access a dictionary
print("\n--- Program 8: Create a Dictionary ---")

student = {
    "name": "Arun",
    "age": 21,
    "department": "AI"
}

print("Student details:", student)
print("Name:", student["name"])
print("Age:", student["age"])


# 9. Add and update dictionary elements
print("\n--- Program 9: Add and Update Dictionary ---")

student = {
    "name": "Arun",
    "age": 21
}

student["department"] = "AI"
student["age"] = 22

print("Updated details:", student)


# 10. Loop through a dictionary
print("\n--- Program 10: Loop Through Dictionary ---")

student = {
    "name": "Arun",
    "age": 21,
    "department": "AI"
}

for key, value in student.items():
    print(key, ":", value)


print("\nAll 10 programs completed successfully!")
