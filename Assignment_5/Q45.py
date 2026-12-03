"""
PYTHON PROGRAMMING ASSIGNMENT 5 - QUESTION 45

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a program to create a new directory using the os module.
"""

from pathlib import Path
directory = Path("new_directory")
directory.mkdir(exist_ok=True)
print("Directory created:", directory.resolve())
