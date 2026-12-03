"""
PYTHON PROGRAMMING ASSIGNMENT 5 - QUESTION 09

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a program to display only those lines of a file that contain a particular word.
"""

from pathlib import Path
path = Path("sample.txt")
if not path.exists(): path.write_text("Python is popular.\nJava is also popular.\nPython is beginner friendly.\n", encoding="utf-8")
word = input("Word to search: ").casefold()
for line in path.read_text(encoding="utf-8").splitlines():
    if word in line.casefold(): print(line)
