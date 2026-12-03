"""
PYTHON PROGRAMMING ASSIGNMENT 5 - QUESTION 47

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a program to check whether a specified path represents a file or directory.
"""

from pathlib import Path
p = Path(input("Enter a path: "))
if p.is_file(): print("The path is a file.")
elif p.is_dir(): print("The path is a directory.")
else: print("The path does not exist or is not accessible.")
