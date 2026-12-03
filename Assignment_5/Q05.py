"""
PYTHON PROGRAMMING ASSIGNMENT 5 - QUESTION 05

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a program to read all lines of a file using the readlines() function.
"""

from pathlib import Path
path = Path("sample.txt")
if not path.exists(): path.write_text("First line\nSecond line\nThird line\n", encoding="utf-8")
with path.open("r", encoding="utf-8") as file: print(file.readlines())
