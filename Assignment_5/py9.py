# ------------------------------------------------------------
# Name    : Aaditya
# Roll No : 250000101002
# Assignment 5 | Question 9: Lines containing a word
# ------------------------------------------------------------
NAME = "Aaditya"
ROLL_NO = "250000101002"
print(f"[{NAME} | Roll No: {ROLL_NO}]\n")
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
if not os.path.exists("sample.txt"):
    with open("sample.txt", "w") as _f:
        _f.write("Hello, my name is Aaditya.\nPython is easy to learn.\nFile handling in Python 3 is simple!\nWelcome to programming 101.\nPython rocks, and Python is fun.\n")

word = input("Enter word to search: ")
with open("sample.txt", "r") as f:
    for line in f:
        if word.lower() in line.lower():
            print(line.strip())
