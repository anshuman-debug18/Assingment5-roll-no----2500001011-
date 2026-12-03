"""
PYTHON PROGRAMMING ASSIGNMENT 5 - QUESTION 08

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a program to count the total number of words in a text file.
"""

from pathlib import Path
path = Path("sample.txt")
if not path.exists(): path.write_text("Python is simple and Python is useful.", encoding="utf-8")
print("Word count =", len(path.read_text(encoding="utf-8").split()))
