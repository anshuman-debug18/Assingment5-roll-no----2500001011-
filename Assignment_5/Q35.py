"""
PYTHON PROGRAMMING ASSIGNMENT 5 - QUESTION 35

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a program to search for a specific word in a file and display whether it exists.
"""

from pathlib import Path
p = Path("text.txt")
if not p.exists(): p.write_text("Python programming", encoding="utf-8")
target = input("Word to search: ").casefold()
words = [w.strip(".,!?;:").casefold() for w in p.read_text(encoding="utf-8").split()]
print("Word exists." if target in words else "Word does not exist.")
