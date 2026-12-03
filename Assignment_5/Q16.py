"""
PYTHON PROGRAMMING ASSIGNMENT 5 - QUESTION 16

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a program to demonstrate the difference between write mode and append mode.
"""

from pathlib import Path
path = Path("mode_demo.txt")
path.write_text("Original content\n", encoding="utf-8")
with path.open("w", encoding="utf-8") as file: file.write("Write mode replaces old content.\n")
with path.open("a", encoding="utf-8") as file: file.write("Append mode adds to the end.\n")
print(path.read_text(encoding="utf-8"))
