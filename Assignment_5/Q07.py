"""
PYTHON PROGRAMMING ASSIGNMENT 5 - QUESTION 07

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a program to count the total number of lines in a text file.
"""

from pathlib import Path
path = Path("sample.txt")
if not path.exists(): path.write_text("First line\nSecond line\nThird line\n", encoding="utf-8")
print("Line count =", len(path.read_text(encoding="utf-8").splitlines()))
