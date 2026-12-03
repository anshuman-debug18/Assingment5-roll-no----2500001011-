"""
PYTHON PROGRAMMING ASSIGNMENT 5 - QUESTION 21

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a program to demonstrate opening a file in read mode (r).
"""

from pathlib import Path
p = Path("mode_demo.txt")
if not p.exists(): p.write_text("Read mode demonstration.\n", encoding="utf-8")
with p.open("r", encoding="utf-8") as file: print(file.read())
