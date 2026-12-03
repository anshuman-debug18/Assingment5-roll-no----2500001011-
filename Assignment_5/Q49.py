"""
PYTHON PROGRAMMING ASSIGNMENT 5 - QUESTION 49

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a program to rename a text file and then display its contents.
"""

from pathlib import Path
old, new = Path("before_rename.txt"), Path("after_rename.txt")
old.write_text("This content remains after renaming.", encoding="utf-8")
old.rename(new)
print(new.read_text(encoding="utf-8"))
