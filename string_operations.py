Day 01 | Python Fundamentals (Hands-on Practice)
Repository: Python-data-engineering

Goal: Practice the basics after studying the theory.

Topics covered:
    1. Printing output
    2. Variables
    3. Data types
    4. Arithmetic operators
    5. Strings
    6. Type conversion
    7. Mini challenge

# 01. Printing output
print("=== Day 01: Python Fundamentals ===")
print("Hello, Python!")
print("I am learning Python for Data Engineering.")

# 02. Variables: store values with meaningful names
student_name = "Deepan"
age = 22
course = "Python"
is_learning = True

print("\n--- Variables ---")
print("Name:", student_name)
print("Age:", age)
print("Course:", course)
print("Currently learning:", is_learning)

# 03. Data types: str, int, float, bool
average_score = 95.5

print("\n--- Data Types ---")
print("student_name ->", type(student_name))
print("age          ->", type(age))
print("average_score ->", type(average_score))
print("is_learning  ->", type(is_learning))

# 04. Arithmetic operators
number_1 = 15
number_2 = 4

print("\n--- Operators ---")
print("Addition:", number_1 + number_2)
print("Subtraction:", number_1 - number_2)
print("Multiplication:", number_1 * number_2)
print("Division:", number_1 / number_2)
print("Floor division:", number_1 // number_2)
print("Remainder:", number_1 % number_2)
print("Power:", number_1 ** 2)

# 05. Working with strings
technology = "python"

print("\n--- Strings ---")
print("Uppercase:", technology.upper())
print("Title case:", technology.title())
print("Number of letters:", len(technology))
print("First character:", technology[0])
print("Last character:", technology[-1])
print("First three letters:", technology[0:3])
print("Reversed:", technology[::-1])

# 06. Type conversion
text_number = "100"
converted_number = int(text_number)

print("\n--- Type Conversion ---")
print("Before conversion:", type(text_number))
print("After conversion:", type(converted_number))
print("After adding 50:", converted_number + 50)
print("String + String (no conversion):", text_number + "50")

# 07. Mini challenge: calculate the total price
item_price = 120
quantity = 3
total_price = item_price * quantity

print("\n--- Mini Challenge ---")
print("Total price:", total_price)
print(f"{quantity} items at {item_price} each = {total_price}")

