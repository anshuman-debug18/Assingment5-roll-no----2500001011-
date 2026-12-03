"""
PYTHON PROGRAMMING ASSIGNMENT 5 - QUESTION 33

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a program to count the number of digits and special characters in a text file.
"""

from pathlib import Path
p = Path("text.txt")
if not p.exists(): p.write_text("Python 123! Assignment #1.", encoding="utf-8")
text = p.read_text(encoding="utf-8")
digits = sum(ch.isdigit() for ch in text)
special = sum(not ch.isalnum() and not ch.isspace() for ch in text)
print("Digits:", digits, "Special characters:", special)
