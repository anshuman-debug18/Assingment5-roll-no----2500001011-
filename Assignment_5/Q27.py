"""
PYTHON PROGRAMMING ASSIGNMENT 5 - QUESTION 27

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a program to display the current file pointer position using tell().
"""

from pathlib import Path
p = Path("pointer.txt")
if not p.exists(): p.write_text("Python file pointer", encoding="utf-8")
with p.open("r", encoding="utf-8") as file:
    print("Initial position:", file.tell())
    file.read(6)
    print("After reading 6 characters:", file.tell())
