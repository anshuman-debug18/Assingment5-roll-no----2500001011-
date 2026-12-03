"""
PYTHON PROGRAMMING ASSIGNMENT 5 - QUESTION 34

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a program to count the occurrences of a particular word in a text file.
"""

from pathlib import Path
p = Path("text.txt")
if not p.exists(): p.write_text("Python is easy. Python is powerful.", encoding="utf-8")
word = input("Word: ").casefold()
words = [w.strip(".,!?;:").casefold() for w in p.read_text(encoding="utf-8").split()]
print("Occurrences =", words.count(word))
