# Lesson 1: Variables & Data Types

## The core idea

A variable is just a **labeled box that holds a value**. Python figures out what *type* of value it is automatically — you don't declare it upfront like you would in Java or C#.

```python
name = "Jinalee"      # str  (text) — always wrapped in quotes
age = 20               # int  (whole number)
gpa = 3.8              # float (decimal number)
is_student = True      # bool (True/False)
```

## Why this matters

Every single thing in Python — a webpage response, a row in an Excel file, a database entry — eventually boils down to these basic types. Get comfortable with them now, and FastAPI, pandas, and automation scripts later will all make a lot more sense, because they're really just moving these same building blocks around.

## Checking a variable's type

```python
print(type(name))   # <class 'str'>
print(type(age))    # <class 'int'>
```

`type()` is your best friend when you're not sure what you're working with — use it whenever you're debugging and something isn't behaving how you expect.

## Coming from Java/C#? One key difference

No semicolons. No curly braces `{}`. **Indentation (spacing) *is* the structure.** Python will literally throw an error if your spacing is inconsistent. This trips up a lot of people coming from strongly-typed languages — so if your code breaks and you can't figure out why, check your indentation first.

```python
# This works
if age > 18:
    print("Adult")

# This breaks — inconsistent indentation
if age > 18:
   print("Adult")
     print("Something else")   # ❌ IndentationError
```

## String formatting with f-strings

The cleanest way to combine text and variables:

```python
print(f"My name is {name} and I'm {age} years old.")
```

Anything inside `{}` gets evaluated as Python code and inserted into the string. You can even do math inside there: `f"Next year I'll be {age + 1}"`.

---

## 🧠 Mini Challenge

Create variables for: your name, your age, your GPA, and whether you're currently a student. Then print all four in one sentence using an f-string.

Try it in `challenge.py` before looking at `solution.py`.

## 🔍 Reflection Question

Why do you think Python needs `type()` at all, if it already "knows" the type when you create the variable? (Hint: think about what happens when a variable's value comes from somewhere *outside* your code — like user input, or a file.)

---
**Next:** [`02-python-intermediate`](../02-python-intermediate) — once you're comfortable here.
