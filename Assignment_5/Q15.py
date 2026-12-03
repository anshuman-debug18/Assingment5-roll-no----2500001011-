"""
PYTHON PROGRAMMING ASSIGNMENT 5 - QUESTION 15

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a program to append additional text to an existing file.
"""

from pathlib import Path
path = Path("notes.txt")
with path.open("a", encoding="utf-8") as file: file.write(input("Text to append: ") + "\n")
print(path.read_text(encoding="utf-8"))
