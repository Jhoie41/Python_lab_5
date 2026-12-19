# Python_lab_5
Modules, Packages and PIP
# Modules, Packages, and PIP

## Project Overview

This project demonstrates how Python uses built-in modules, custom modules, packages, and external libraries. It covers importing modules, creating reusable functions, organizing code into packages, and installing third-party packages using PIP.

## Project Objectives

- Use Python built-in modules such as `math`, `random`, and `platform`.
- Create custom functions and organize them into a Python package.
- Import and use functions from a custom package.
- Install and use an external Python package with PIP.

## Project Structure

```text
Python_Builtin_Modules_Assignment/
│
├── builtin_usage.py
├── mypackage/
│   ├── __init__.py
│   └── utilities.py
├── use_utilities.py
├── external_package.py
```

## Tasks Completed

### Task 1: Using Built-in Modules

The `builtin_usage.py` script imports three built-in Python modules:

- `math`: Calculates the square root and rounds it down.
- `random`: Generates a random integer between 1 and 100.
- `platform`: Retrieves the operating system name and Python version.

**Example Output:**

```text
Random Number: 50
Square Root (floored): 7
Operating System: Windows
Python Version: 3.15.2
```

*Note: The random number and Python version may differ depending on the computer and Python installation.*

### Task 2: Creating and Importing a Custom Module

The `mypackage` folder contains:

- `utilities.py`: Defines the `greet(name)` and `factorial(n)` functions.
- `__init__.py`: An empty file that identifies the folder as a traditional Python package.

The `use_utilities.py` script imports the utilities module and calls both functions.

**Example Output:**

```text
Greeting: Hello, Joy! Welcome to Python.
Factorial of 5: 1
```

### Task 3: Using PIP and an External Package

This project uses **Colorama**, an external Python package that allows colored terminal output.

To install Colorama, run:

```bash
py -m pip install colorama
```

The `external_package.py` script demonstrates how to import Colorama and display messages in different colors.

**Example Output:**

```text
Hello! Welcome to Python programming.
I am learning how to use external packages.
This message is printed in red.
This message has a yellow background.
This is a bright text message.
```

The messages appear in different colors when displayed in a supported terminal.

## How to Run the Programs

### Requirements

- Python 3 installed.
- PIP installed.
- Colorama installed.

### Installation

Install the external package:

```bash
py -m pip install colorama
```

### Run the scripts

Open a terminal in the main project directory and execute:

```bash
py builtin_usage.py
```

```bash
py use_utilities.py
```

```bash
py external_package.py
```

Run each script separately to see its output.

## Learning Reflection

Through this assignment, I learned how to import and use Python built-in modules to perform different tasks. I also learned how to create reusable functions, organize them into a package, and import them into another Python script.

Additionally, I learned how to use PIP to install an external package and how to use Colorama to display colored messages in the terminal.

Overall, this exercise improved my understanding of Python modules, packages, code organization, and external libraries.

## Author

Python Programming Student
