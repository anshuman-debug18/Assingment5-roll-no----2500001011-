"""
PYTHON PROGRAMMING ASSIGNMENT 5 - QUESTION 40

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a program to merge the contents of two text files into a third file.
"""

from pathlib import Path
a, b, out = Path("first.txt"), Path("second.txt"), Path("merged.txt")
if not a.exists(): a.write_text("Content from first file.\n", encoding="utf-8")
if not b.exists(): b.write_text("Content from second file.\n", encoding="utf-8")
out.write_text(a.read_text(encoding="utf-8") + b.read_text(encoding="utf-8"), encoding="utf-8")
print(out.read_text(encoding="utf-8"))
