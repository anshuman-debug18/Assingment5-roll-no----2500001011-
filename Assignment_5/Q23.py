"""
PYTHON PROGRAMMING ASSIGNMENT 5 - QUESTION 23

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a program to demonstrate opening a file in append mode (a).
"""

from pathlib import Path
with Path("append_mode.txt").open("a", encoding="utf-8") as file: file.write("A new appended line.\n")
print(Path("append_mode.txt").read_text(encoding="utf-8"))
