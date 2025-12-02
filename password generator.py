import random

# Character pools
capital_let = "AIYQWERTYUIOPASDFGHJKLZXCVBNMZZZ"
small_let = "aiyqwertyuiopasdfghjklzxcvbnmzzz"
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
