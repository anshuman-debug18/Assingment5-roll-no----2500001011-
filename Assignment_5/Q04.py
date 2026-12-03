"""
PYTHON PROGRAMMING ASSIGNMENT 5 - QUESTION 04

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a program to read a file line by line using the readline() function.
"""

from pathlib import Path
path = Path("sample.txt")
if not path.exists(): path.write_text("First line\nSecond line\nThird line\n", encoding="utf-8")
with path.open("r", encoding="utf-8") as file:
    line = file.readline()
    while line:
        print(line, end="")
        line = file.readline()
