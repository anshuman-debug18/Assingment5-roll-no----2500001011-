"""
PYTHON PROGRAMMING ASSIGNMENT 5 - QUESTION 32

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a program to count the number of uppercase and lowercase letters in a file.
"""

from pathlib import Path
p = Path("text.txt")
if not p.exists(): p.write_text("Python FILE Example\nAnshuman", encoding="utf-8")
text = p.read_text(encoding="utf-8")
print("Uppercase:", sum(ch.isupper() for ch in text))
print("Lowercase:", sum(ch.islower() for ch in text))
