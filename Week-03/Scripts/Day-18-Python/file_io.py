# Demonstrating file writing and reading in Python

# Write content to a text file
with open("sample.txt", "w") as file:
    file.write("Python File Handling\n")
    file.write("Learning to read and write files.\n")
    file.write("Day 18 Practical Exercise.\n")

print("File written successfully.")

# Read the contents of the file
with open("sample.txt", "r") as file:
    content = file.read()

print("\nFile Contents:")
print(content)





