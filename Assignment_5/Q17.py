"""
PYTHON PROGRAMMING ASSIGNMENT 5 - QUESTION 17

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a program to copy the contents of one text file into another file.
"""

from pathlib import Path
source, destination = Path("source.txt"), Path("copy.txt")
if not source.exists(): source.write_text("Text to be copied.\n", encoding="utf-8")
destination.write_text(source.read_text(encoding="utf-8"), encoding="utf-8")
print(destination.read_text(encoding="utf-8"))
