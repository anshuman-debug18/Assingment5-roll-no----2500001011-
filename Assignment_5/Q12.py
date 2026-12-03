"""
PYTHON PROGRAMMING ASSIGNMENT 5 - QUESTION 12

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a program to write five student names into a text file.
"""

from pathlib import Path
names = ["Anshuman", "Aarav", "Riya", "Neha", "Kabir"]
Path("students.txt").write_text("\n".join(names) + "\n", encoding="utf-8")
print("Five student names written to students.txt")
