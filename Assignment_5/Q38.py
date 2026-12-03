"""
PYTHON PROGRAMMING ASSIGNMENT 5 - QUESTION 38

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a program to read a text file and convert all lowercase letters into uppercase letters in another file.
"""

from pathlib import Path
source, destination = Path("lowercase.txt"), Path("uppercase.txt")
if not source.exists(): source.write_text("python file handling\n", encoding="utf-8")
destination.write_text(source.read_text(encoding="utf-8").upper(), encoding="utf-8")
print(destination.read_text(encoding="utf-8"))
