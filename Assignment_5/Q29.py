"""
PYTHON PROGRAMMING ASSIGNMENT 5 - QUESTION 29

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a program to read a file from a specified file pointer position.
"""

from pathlib import Path
p = Path("seek_read.txt")
p.write_text("0123456789", encoding="utf-8")
with p.open("r", encoding="utf-8") as file:
    file.seek(5)
    print("Text from position 5:", file.read())
