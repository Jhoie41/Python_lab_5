
# Requires colorama; install with: pip install colorama

# Import the colorama package
from colorama import Fore, Back, Style, init

# Initialize colorama
init(autoreset=True)

# Print messages using different colors
print(Fore.GREEN + "Hello! Welcome to Python programming.")

print(Fore.BLUE + "I am learning how to use external packages.")

print(Fore.RED + "This message is printed in red.")

print(Back.YELLOW + "This message has a yellow background.")

print(Style.BRIGHT + "This is a bright text message.")
