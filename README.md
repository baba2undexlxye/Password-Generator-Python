# Password-Generator-Python
---
🔐 Password Generator – Python

A simple, customizable password generator written in Python. This program creates strong, random passwords by combining uppercase letters, lowercase letters, numbers, and special characters. You can also easily enable or disable each category to suit your security needs.
---
📌 Features

Generates multiple passwords at once

Adjustable password length

Toggle character types (uppercase, lowercase, digits, special characters)

Uses random.choices() for secure randomization

Clean, beginner-friendly codebase

Fully customizable and extendable
---
🧠 How It Works

The script builds a character pool based on your selections:

Uppercase letters

Lowercase letters

Numbers

Special characters

Then it uses Python’s random.choices() to generate strong passwords with repeated characters allowed — ideal for secure password creation.
---

🧩 Code Example

import random

# Character pools
capital_let = "QWERTYUIOPASDFGHJKLZXCVBNM"
small_let = "qwertyuiopasdfghjklzxcvbnm"
numbers = "1234567890"
special_char = "?,.<>!%]${£*)|#@"

# Toggle which sets to include
use_upper = True
use_lower = True
use_digits = True
use_special = True

# Build final pool
char_pool = ""

if use_upper:
    char_pool += capital_let
if use_lower:
    char_pool += small_let
if use_digits:
    char_pool += numbers
if use_special:
    char_pool += special_char

# Settings
password_length = 20
password_count = 10

# Generate passwords
for _ in range(password_count):
    password = "".join(random.choices(char_pool, k=password_length))
    print(password)

