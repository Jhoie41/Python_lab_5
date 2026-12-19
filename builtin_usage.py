
# Import the built-in modules
import math
import random
import platform

# Generate a random integer between 1 and 100
random_number = random.randint(1, 100)

# Calculate the square root and round it down
square_root = math.floor(math.sqrt(random_number))

# Get the operating system name
os_name = platform.system()

# Get the Python version
python_version = platform.python_version()

# Display the results
print("Random Number:", random_number)
print("Square Root (floored):", square_root)
print("Operating System:", os_name)
print("Python Version:", python_version)
