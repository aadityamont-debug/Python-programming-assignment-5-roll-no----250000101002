# ------------------------------------------------------------
# Name    : Aaditya
# Roll No : 250000101002
# Assignment 5 | Question 16: Write mode vs append mode
# ------------------------------------------------------------
NAME = "Aaditya"
ROLL_NO = "250000101002"
print(f"[{NAME} | Roll No: {ROLL_NO}]\n")
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
if not os.path.exists("sample.txt"):
    with open("sample.txt", "w") as _f:
        _f.write("Hello, my name is Aaditya.\nPython is easy to learn.\nFile handling in Python 3 is simple!\nWelcome to programming 101.\nPython rocks, and Python is fun.\n")

with open("mode_demo.txt", "w") as f:
    f.write("Hello\n")
with open("mode_demo.txt", "a") as f:
    f.write("World\n")
print("After 'a' mode:\n" + open("mode_demo.txt").read())
with open("mode_demo.txt", "w") as f:
    f.write("Overwritten\n")
print("After 'w' mode:\n" + open("mode_demo.txt").read())
