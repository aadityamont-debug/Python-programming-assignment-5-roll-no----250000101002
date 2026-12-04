# ------------------------------------------------------------
# Name    : Aaditya
# Roll No : 250000101002
# Assignment 5 | Question 47: File or directory
# ------------------------------------------------------------
NAME = "Aaditya"
ROLL_NO = "250000101002"
print(f"[{NAME} | Roll No: {ROLL_NO}]\n")
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
if not os.path.exists("sample.txt"):
    with open("sample.txt", "w") as _f:
        _f.write("Hello, my name is Aaditya.\nPython is easy to learn.\nFile handling in Python 3 is simple!\nWelcome to programming 101.\nPython rocks, and Python is fun.\n")

import os
os.makedirs("demo_dir", exist_ok=True)
for path in ("sample.txt", "demo_dir", "missing.txt"):
    if os.path.isfile(path):
        print(path, "-> File")
    elif os.path.isdir(path):
        print(path, "-> Directory")
    else:
        print(path, "-> Does not exist")
