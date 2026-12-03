"""
PYTHON PROGRAMMING ASSIGNMENT 5 - QUESTION 10

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a program to display the contents of a file in reverse order of lines.
"""

from pathlib import Path
path = Path("sample.txt")
if not path.exists(): path.write_text("Line one\nLine two\nLine three\n", encoding="utf-8")
for line in reversed(path.read_text(encoding="utf-8").splitlines()): print(line)
