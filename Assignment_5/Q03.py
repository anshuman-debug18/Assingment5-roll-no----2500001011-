"""
PYTHON PROGRAMMING ASSIGNMENT 5 - QUESTION 03

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a program to read only the first 10 characters from a file.
"""

from pathlib import Path
path = Path("sample.txt")
if not path.exists(): path.write_text("This is the first ten characters example.", encoding="utf-8")
with path.open("r", encoding="utf-8") as file: print(file.read(10))
