"""
PYTHON PROGRAMMING ASSIGNMENT 5 - QUESTION 41

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a program to check whether a specified file exists using standard file-related functions.
"""

from pathlib import Path
filename = input("Enter filename to check: ")
p = Path(filename)
print("File exists." if p.is_file() else "File does not exist.")
