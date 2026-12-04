# Demonstrating os and sys modules in Python

import os
import sys

# Display the current working directory
print("Current Directory:", os.getcwd())

# Check whether a file exists
filename = "sample.txt"

if os.path.exists(filename):
    print(f"{filename} exists.")
else:
    print(f"{filename} does not exist.")

# Display files and directories
print("\nFiles in Current Directory:")
print(os.listdir("."))

# Display command-line arguments
print("\nCommand-Line Arguments:")
print(sys.argv)




