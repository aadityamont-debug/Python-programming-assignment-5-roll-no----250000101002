# ------------------------------------------------------------
# Name    : Aaditya
# Roll No : 250000101002
# Assignment 5 | Question 50: Create, write, read, close, delete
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
f = open("lifecycle.txt", "w")
f.write("Step 1: created\nStep 2: written\n")
f.close()
f = open("lifecycle.txt", "r")
print(f.read())
f.close()
print("Closed:", f.closed)
os.remove("lifecycle.txt")
print("Deleted. Exists:", os.path.exists("lifecycle.txt"))
