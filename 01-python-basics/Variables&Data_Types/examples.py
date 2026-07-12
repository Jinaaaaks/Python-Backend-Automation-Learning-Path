# Lesson 1: Variables & Data Types — Examples
# Run this file directly to see the output: python examples.py

# --- Basic variable assignment ---
# Python infers the type automatically based on the value you assign
name = "Jinalee"        # str: text always goes in quotes (single or double)
age = 20                 # int: whole number, no decimal
gpa = 3.8                # float: has a decimal point
is_student = True        # bool: only ever True or False (capitalized, no quotes)

# --- Checking types ---
# type() tells you exactly what kind of value you're dealing with
# useful when debugging, or when a value comes from somewhere you don't control
print(type(name))        # <class 'str'>
print(type(age))         # <class 'int'>
print(type(gpa))         # <class 'float'>
print(type(is_student))  # <class 'bool'>

print("---")

# --- f-strings: the clean way to combine text and variables ---
# put an f right before the opening quote, then wrap variables in {}
print(f"My name is {name} and I'm {age} years old.")

# you can even do calculations inside the {}
print(f"Next year I'll be {age + 1}.")

# and chain multiple variables together
print(f"{name} has a GPA of {gpa} and is currently a student: {is_student}")

print("---")

# --- A quick preview: what happens when a type ISN'T what you expect ---
# this is a taste of why type() matters — input from outside your code
# (like a form, a file, or an API request) often arrives as a string,
# even if it "looks like" a number
user_input_age = "20"   # this is a STRING, not an int, even though it looks like one
print(type(user_input_age))  # <class 'str'>

# if you tried to do math on it directly, it would break:
# print(user_input_age + 1)  # ❌ TypeError: can only concatenate str (not "int") to str

# you have to convert it first:
converted_age = int(user_input_age)
print(type(converted_age))   # <class 'int'>
print(converted_age + 1)     # 21 — now it works
