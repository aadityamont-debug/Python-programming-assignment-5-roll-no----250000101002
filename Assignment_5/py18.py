# ------------------------------------------------------------
# Name    : Aaditya
# Roll No : 250000101002
# Assignment 5 | Question 18: Student details in file
# ------------------------------------------------------------
NAME = "Aaditya"
ROLL_NO = "250000101002"
print(f"[{NAME} | Roll No: {ROLL_NO}]\n")
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
if not os.path.exists("sample.txt"):
    with open("sample.txt", "w") as _f:
        _f.write("Hello, my name is Aaditya.\nPython is easy to learn.\nFile handling in Python 3 is simple!\nWelcome to programming 101.\nPython rocks, and Python is fun.\n")

with open("student_details.txt", "w") as f:
    f.write(f"Name: {NAME}\nRoll Number: {ROLL_NO}\nMarks: 88\n")
print(open("student_details.txt").read())
