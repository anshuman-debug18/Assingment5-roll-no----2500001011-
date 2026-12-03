"""
PYTHON PROGRAMMING ASSIGNMENT 5 - QUESTION 06

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a program to count the total number of characters in a text file.
"""

from pathlib import Path
path = Path("sample.txt")
if not path.exists(): path.write_text("Count characters in this file.\n", encoding="utf-8")
print("Character count =", len(path.read_text(encoding="utf-8")))
