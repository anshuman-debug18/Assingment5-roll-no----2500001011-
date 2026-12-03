"""
PYTHON PROGRAMMING ASSIGNMENT 5 - QUESTION 20

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a program to store the first 100 natural numbers in a text file.
"""

from pathlib import Path
Path("natural_numbers.txt").write_text(" ".join(str(n) for n in range(1, 101)), encoding="utf-8")
print("Numbers 1 to 100 saved.")
