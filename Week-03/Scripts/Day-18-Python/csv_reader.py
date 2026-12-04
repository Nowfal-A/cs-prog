# Demonstrating CSV file handling in Python

import csv

# Create a sample CSV file
with open("students.csv", "w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow(["Name", "Age", "Course"])
    writer.writerow(["Ahmed", 22, "Cybersecurity"])
    writer.writerow(["Ali", 24, "Networking"])
    writer.writerow(["Sara", 21, "Python"])

print("CSV file created successfully.")

# Read and display the CSV contents
with open("students.csv", "r") as file:
    reader = csv.reader(file)

    print("\nCSV File Contents:")

    for row in reader:
        print(row)










