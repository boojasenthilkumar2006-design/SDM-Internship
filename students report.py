
import csv
import json
import os

# STEP 1: Read CSV or JSON file
def read_data(filename):

    if not os.path.exists(filename):
        print("File not found!")
        return []

    if filename.endswith(".csv"):
        with open(filename, "r", newline="", encoding="utf-8-sig") as file:
            reader = csv.DictReader(file)
            data = list(reader)

    elif filename.endswith(".json"):
        with open(filename, "r", encoding="utf-8") as file:
            data = json.load(file)

        if isinstance(data, dict):
            data = data.get("students", [])

    else:
        print("Unsupported file format!")
        return []

    return data


# STEP 2: Clean the data
def clean_data(data):

    cleaned_data = []
    seen = set()

    for row in data:

        name = str(row.get("name") or "").strip()
        age = str(row.get("age") or "").strip()
        marks = str(row.get("marks") or "").strip()
        city = str(row.get("city") or "").strip()

        # Remove completely empty records
        if not any([name, age, marks, city]):
            continue

        # Replace missing values
        if name == "":
            name = "Unknown"

        if city == "":
            city = "Unknown"

        try:
            age = int(age) if age else 0
        except ValueError:
            age = 0

        try:
            marks = float(marks) if marks else 0
        except ValueError:
            marks = 0

        student = {
            "name": name,
            "age": age,
            "marks": marks,
            "city": city
        }

        # Remove duplicate records
        record = tuple(student.values())

        if record not in seen:
            seen.add(record)
            cleaned_data.append(student)

    return cleaned_data


# STEP 3: Generate report
def generate_report(data):

    total = len(data)

    report = "STUDENT DATA ANALYSIS REPORT\n"
    report += "============================\n\n"

    if total == 0:
        report += "No student records found.\n"

    else:
        total_marks = sum(s["marks"] for s in data)
        average = total_marks / total

        highest = max(s["marks"] for s in data)
        lowest = min(s["marks"] for s in data)

        passed = sum(1 for s in data if s["marks"] >= 40)
        failed = total - passed

        report += f"Total Students: {total}\n"
        report += f"Average Marks: {average:.2f}\n"
        report += f"Highest Marks: {highest}\n"
        report += f"Lowest Marks: {lowest}\n"
        report += f"Passed Students: {passed}\n"
        report += f"Failed Students: {failed}\n\n"

        report += "CLEANED STUDENT DATA\n"
        report += "====================\n"

        for s in data:
            report += f"\nName: {s['name']}\n"
            report += f"Age: {s['age']}\n"
            report += f"Marks: {s['marks']}\n"
            report += f"City: {s['city']}\n"

    # Save report
    with open("report.txt", "w", encoding="utf-8") as file:
        file.write(report)

    print("\nReport generated successfully!")
    print(report)


# STEP 4: Main program
print("STUDENT DATA CLEANING PROJECT")
print("=============================")

filename = input("Enter CSV or JSON filename: ")

data = read_data(filename)

cleaned_data = clean_data(data)

generate_report(cleaned_data)
