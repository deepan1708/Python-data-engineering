🐍 Day 02: Python Operators
📌 Python for Data Engineering
Beginner to Advanced Learning Journey

Author: Deepan Saravanan
Level: Beginner
Topic: Python Operators
Previous: Day 01, Python Fundamentals

🎯 Learning Objectives

By the end of this lesson, you will understand:

What operators are in Python
Arithmetic operators
Comparison operators
Assignment operators
Logical operators
Membership operators
Identity operators
Operator precedence
How operators are used in Data Engineering
📑 Table of Contents
What Are Python Operators?
Arithmetic Operators
Comparison Operators
Assignment Operators
Logical Operators
Membership Operators
Identity Operators
Operator Precedence
Operators in Data Engineering
Common Mistakes
Interview Questions
Practice Tasks
Quick Revision
1. What Are Python Operators?

Operators are special symbols or keywords used to perform operations on variables and values.

The values the operator works on are called operands.
An operator together with its operands forms an expression.
python
a = 10
b = 5
print(a + b)      # 15

Here + is the operator, a and b are the operands, and a + b is the expression.

Types of operators
Type	Operators	Returns
Arithmetic	+ - * / // % **	A number
Comparison	== != > < >= <=	True or False
Assignment	= += -= *= /= //= %= **=	Stores a value
Logical	and or not	True or False (or an operand)
Membership	in not in	True or False
Identity	is is not	True or False

Python also has bitwise operators (&, |, ^, ~, <<, >>). They work on binary digits and are rarely needed in everyday data engineering, so they are not covered here.

2. Arithmetic Operators

Used for mathematical calculations.

Operator	Name	Example	Result
+	Addition	17 + 5	22
-	Subtraction	17 - 5	12
*	Multiplication	17 * 5	85
/	Division	17 / 5	3.4
//	Floor division	17 // 5	3
%	Modulus (remainder)	17 % 5	2
**	Exponent (power)	17 ** 2	289
python
a = 17
b = 5

print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)
print("Floor division:", a // b)
print("Modulus:", a % b)
print("Power:", a ** 2)

Output

Addition: 22
Subtraction: 12
Multiplication: 85
Division: 3.4
Floor division: 3
Modulus: 2
Power: 289
Points to remember
/ always returns a float, even when the division is exact.
// rounds down (towards negative infinity), not towards zero.
% gives the remainder, and a == (a // b) * b + (a % b) is always true.
python
print(10 / 5)       # 2.0
print(7 // 2)       # 3
print(-7 // 2)      # -4  (floors down, not -3)
print(-7 % 2)       # 1
print(divmod(17, 5))   # (3, 2)  quotient and remainder together
3. Comparison Operators

Compare two values and return True or False.

Operator	Meaning	Example	Result
==	Equal to	5 == 5	True
!=	Not equal to	5 != 3	True
>	Greater than	5 > 3	True
<	Less than	5 < 3	False
>=	Greater than or equal to	5 >= 5	True
<=	Less than or equal to	5 <= 3	False
python
x = 20
y = 30

print(x == y)     # False
print(x != y)     # True
print(x < y)      # True
print(x >= 20)    # True
Chained comparison

Python allows a condition like a mathematical expression.

python
age = 25
print(18 <= age <= 60)    # True, same as (18 <= age) and (age <= 60)
Comparing different types
python
print("10" == 10)         # False, a string is never equal to an int
print("apple" < "banana") # True, strings compare alphabetically
print(10 == 10.0)         # True, int and float with the same value are equal
4. Assignment Operators

Assign a value to a variable. Compound operators update the variable using its current value.

Operator	Example	Same as
=	x = 10	assign 10 to x
+=	x += 5	x = x + 5
-=	x -= 5	x = x - 5
*=	x *= 5	x = x * 5
/=	x /= 5	x = x / 5
//=	x //= 5	x = x // 5
%=	x %= 5	x = x % 5
**=	x **= 2	x = x ** 2
python
x = 10
x += 5
print(x)      # 15
x -= 3
print(x)      # 12
x *= 2
print(x)      # 24
x //= 5
print(x)      # 4
x **= 2
print(x)      # 16

A very common use is a running counter or total:

python
total = 0
total += 120
total += 80
print(total)      # 200
5. Logical Operators

Combine conditions.

Operator	Meaning	Example	Result
and	True only if both are True	True and False	False
or	True if at least one is True	True or False	True
not	Reverses the result	not True	False

Truth table

A	B	A and B	A or B
True	True	True	True
True	False	False	True
False	True	False	True
False	False	False	False
python
age = 25
salary = 45000

print(age > 18 and salary > 30000)     # True
print(age > 60 or salary > 30000)      # True
print(not (age > 18))                  # False
Short-circuit evaluation

Python stops evaluating as soon as the result is known.

A and B: if A is False, B is never evaluated.
A or B: if A is True, B is never evaluated.
python
def check():
    print("check() was called")
    return True

print(False and check())     # False, check() never runs
print(True or check())       # True, check() never runs
and and or return an operand

They return one of the operands, not always True or False.

python
print(0 or 5)              # 5
print("" or "Unknown")     # Unknown
print(10 and 20)           # 20
print(0 and 20)            # 0

or is often used to give a default value:

python
city = "" or "Unknown"
print(city)      # Unknown

Caution: or treats 0, "" and None as missing. quantity = 0 or 10 gives 10, which is wrong if 0 is a valid quantity.

6. Membership Operators

Check whether a value is present in a sequence or collection.

Operator	Meaning
in	True if the value is found
not in	True if the value is not found
python
print("a" in "data")                # True
print("py" in "python")             # True
print(3 in [1, 2, 3])               # True
print(10 not in (1, 2, 3))          # True
print(2 in {1, 2, 3})               # True
With a dictionary, in checks keys, not values
python
row = {"id": 1, "name": "Asha", "city": "Chennai"}

print("name" in row)       # True  (key)
print("Asha" in row)       # False (value)
print("Asha" in row.values())   # True
Why sets are faster for lookup

Checking x in some_list scans the list item by item. Checking x in some_set is a fast hash lookup (on average, constant time). When you check membership many times in a large collection, convert it to a set first.

7. Identity Operators

Check whether two variables refer to the same object in memory.

Operator	Meaning
is	True if both names point to the same object
is not	True if they point to different objects
python
a = [1, 2, 3]
b = [1, 2, 3]
c = a

print(a == b)      # True  (same values)
print(a is b)      # False (two different lists)
print(a is c)      # True  (c is another name for the same list)
== vs is
	==	is
Compares	Values	Memory identity
Use for	Numbers, strings, lists, any value	None, True, False
Checking for None
python
result = None

print(result is None)        # correct way
print(result is not None)    # False

None is a single object, so is None is the recommended check (PEP 8).

8. Operator Precedence

When an expression has several operators, Python evaluates them in a fixed order. Highest priority first:

Priority	Operators
1 (highest)	( ) parentheses
2	**
3	unary +x, -x
4	* / // %
5	+ -
6	== != > < >= <= in not in is is not
7	not
8	and
9 (lowest)	or
python
print(2 + 3 * 4)          # 14
print((2 + 3) * 4)        # 20
print(2 ** 3 ** 2)        # 512  (** is evaluated right to left: 3 ** 2 first)
print(-2 ** 2)            # -4   (** before the minus sign)
print(True or False and False)   # True  (and before or)

Rule of thumb: when in doubt, use parentheses. They make the code easier to read and remove any guesswork.

9. Operators in Data Engineering
1. Splitting data into batches (// and %)
python
total_rows = 1050
batch_size = 100

full_batches = total_rows // batch_size
leftover_rows = total_rows % batch_size

print(full_batches)      # 10
print(leftover_rows)     # 50
2. Filtering records (comparison and logical)
python
rows = [
    {"id": 1, "name": "Asha", "salary": 40000},
    {"id": 2, "name": "Ravi", "salary": 55000},
    {"id": 3, "name": "Meena", "salary": 62000},
]

high_earners = [r for r in rows if r["salary"] > 50000 and r["id"] != 2]
print(high_earners)
3. Validating a record (membership, comparison, logical)
python
row = {"id": 101, "name": "Asha", "salary": 45000}

is_valid = (
    "id" in row
    and row["salary"] > 0
    and row["name"] != ""
)
print(is_valid)      # True
4. Detecting missing data (identity)
python
row = {"id": 101, "name": "Asha", "email": None}

if row["email"] is None:
    print("Email is missing")
5. Running totals (assignment)
python
amounts = [120, 80, 50]
total = 0
for amount in amounts:
    total += amount
print(total)      # 250
6. Even and odd split (%)
python
for record_id in range(1, 7):
    group = "A" if record_id % 2 == 0 else "B"
    print(record_id, group)
7. Fast duplicate check (membership with a set)
python
seen_ids = set()
incoming = [101, 102, 101, 103, 102]

for record_id in incoming:
    if record_id in seen_ids:
        print("Duplicate:", record_id)
    else:
        seen_ids.add(record_id)
10. Common Mistakes
Mistake	Problem	Fix
if x = 5:	= assigns, it does not compare, and causes a SyntaxError	Use ==
x == None	Works but not the recommended style	Use x is None
a is b to compare values	is checks identity, not equality	Use == for values
"10" + 5	TypeError: cannot add str and int	Convert first: int("10") + 5
5 / 2 expecting 2	/ always returns a float	Use // for floor division
0.1 + 0.2 == 0.3	False, because of float precision	Use math.isclose()
a or b and c	and runs before or, which may surprise you	Add parentheses
"Asha" in row	Checks dictionary keys, not values	Use row.values()
Float comparison done properly
python
import math

print(0.1 + 0.2 == 0.3)               # False
print(math.isclose(0.1 + 0.2, 0.3))   # True
