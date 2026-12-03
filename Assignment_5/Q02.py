"""
PYTHON PROGRAMMING ASSIGNMENT 5 - QUESTION 02

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a program to read the entire contents of a file using the read() function.
"""

from pathlib import Path
path = Path("sample.txt")
if not path.exists(): path.write_text("Python file handling example.\n", encoding="utf-8")
with path.open("r", encoding="utf-8") as file: content = file.read()
print(content)
