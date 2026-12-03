"""
PYTHON PROGRAMMING ASSIGNMENT 5 - QUESTION 28

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a program to change the file pointer position using seek().
"""

from pathlib import Path
p = Path("seek_demo.txt")
p.write_text("ABCDEFGHIJ", encoding="utf-8")
with p.open("r", encoding="utf-8") as file:
    file.seek(4)
    print("Position:", file.tell(), "Remaining text:", file.read())
