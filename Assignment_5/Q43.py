"""
PYTHON PROGRAMMING ASSIGNMENT 5 - QUESTION 43

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a program to rename an existing file using the os module.
"""

from pathlib import Path
old = Path("old_name.txt")
new = Path("new_name.txt")
if not old.exists(): old.write_text("File to rename.", encoding="utf-8")
old.rename(new)
print("Renamed to", new.name)
