# ------------------------------------------------------------
# Name    : Aaditya
# Roll No : 250000101002
# Assignment 5 | Question 40: Merge two files
# ------------------------------------------------------------
NAME = "Aaditya"
ROLL_NO = "250000101002"
print(f"[{NAME} | Roll No: {ROLL_NO}]\n")
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
if not os.path.exists("sample.txt"):
    with open("sample.txt", "w") as _f:
        _f.write("Hello, my name is Aaditya.\nPython is easy to learn.\nFile handling in Python 3 is simple!\nWelcome to programming 101.\nPython rocks, and Python is fun.\n")

with open("file_one.txt", "w") as f:
    f.write("Contents of file one\n")
with open("file_two.txt", "w") as f:
    f.write("Contents of file two\n")
with open("merged.txt", "w") as out:
    for name in ("file_one.txt", "file_two.txt"):
        with open(name) as f:
            out.write(f.read())
print(open("merged.txt").read())
