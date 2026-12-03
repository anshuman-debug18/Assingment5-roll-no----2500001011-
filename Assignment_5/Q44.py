"""
PYTHON PROGRAMMING ASSIGNMENT 5 - QUESTION 44

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a program to delete an existing file using the os module.
"""

from pathlib import Path
p = Path("delete_me.txt")
p.write_text("This file will be deleted.", encoding="utf-8")
p.unlink()
print("File deleted:", not p.exists())
