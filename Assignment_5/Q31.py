"""
PYTHON PROGRAMMING ASSIGNMENT 5 - QUESTION 31

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a program to count the number of vowels in a text file.
"""

from pathlib import Path
p = Path("text.txt")
if not p.exists(): p.write_text("Education is important. Python is useful.", encoding="utf-8")
text = p.read_text(encoding="utf-8").lower()
print("Vowel count =", sum(ch in "aeiou" for ch in text))
