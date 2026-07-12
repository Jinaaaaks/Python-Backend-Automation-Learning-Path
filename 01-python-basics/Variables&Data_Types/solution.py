# Lesson 1: Mini Challenge — Solution
# There's no single "correct" version of this — the goal is that you understand
# WHY each line works, not that it matches exactly.

# Step 1: create the 4 variables, one per data type
name = "Jinalee"          # str
age = 20                   # int
gpa = 3.8                  # float
is_student = True          # bool

# Step 2: combine them into one f-string
# note: is_student will print as "True" or "False" automatically — no conversion needed
print(f"My name is {name}, I'm {age} years old, my GPA is {gpa}, "
      f"and I am currently a student: {is_student}")

# --- Why this works ---
# f-strings evaluate whatever is inside {} as real Python code, then convert
# the result to text (a string) automatically. That's why you don't need to
# manually convert age (an int) or is_student (a bool) before printing them —
# Python does that conversion for you inside the f-string.

# --- Reflection answer ---
# type() matters beyond "what did I just create" because not everything in your
# code comes from YOU assigning a value directly. When data comes from outside —
# user input, a file, an API request, a form submission — Python often receives
# it as a string by default, even if it looks like a number or a boolean.
# You'll hit this constantly once we get to FastAPI: data coming in from a
# request needs to be checked/converted before you can safely do math or logic on it.
