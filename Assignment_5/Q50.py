"""
PYTHON PROGRAMMING ASSIGNMENT 5 - QUESTION 50

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a program to create a text file, write data into it, read its contents, close it and finally delete it.
"""

from pathlib import Path
p = Path("temporary_data.txt")
p.write_text("Temporary file data.", encoding="utf-8")
print("Created and wrote:", p.read_text(encoding="utf-8"))
p.unlink()
print("Closed automatically by Path operations; deleted:", not p.exists())
