"""
PYTHON PROGRAMMING ASSIGNMENT 5 - QUESTION 24

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a program to demonstrate opening a file in read and write mode (r+).
"""

from pathlib import Path
p = Path("rplus_demo.txt")
if not p.exists(): p.write_text("Original text", encoding="utf-8")
with p.open("r+", encoding="utf-8") as file:
    old = file.read()
    file.seek(0)
    file.write("Updated")
print(p.read_text(encoding="utf-8"))
