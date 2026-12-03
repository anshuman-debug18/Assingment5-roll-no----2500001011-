"""
PYTHON PROGRAMMING ASSIGNMENT 5 - QUESTION 42

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a program to display the name and other available information of a file using appropriate file-related functions.
"""

from pathlib import Path
p = Path(input("Enter file path: "))
if p.exists():
    print("Name:", p.name)
    print("Suffix:", p.suffix)
    print("Parent directory:", p.parent)
    print("Size (bytes):", p.stat().st_size if p.is_file() else "Not a file")
else: print("Path does not exist.")
