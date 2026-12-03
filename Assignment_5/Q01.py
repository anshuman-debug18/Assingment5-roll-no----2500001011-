"""
PYTHON PROGRAMMING ASSIGNMENT 5 - QUESTION 01

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a Python program to open an existing text file in read mode and display its contents.
"""

from pathlib import Path
path = Path("sample.txt")
if not path.exists(): path.write_text("Welcome to file handling in Python.\n", encoding="utf-8")
with path.open("r", encoding="utf-8") as file: print(file.read())
