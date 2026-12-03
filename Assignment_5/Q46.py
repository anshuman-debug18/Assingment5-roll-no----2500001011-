"""
PYTHON PROGRAMMING ASSIGNMENT 5 - QUESTION 46

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a program to display all filenames present in a specified directory.
"""

from pathlib import Path
directory = Path(input("Enter directory path (blank for current): ") or ".")
if directory.is_dir():
    for item in directory.iterdir():
        if item.is_file(): print(item.name)
else: print("Directory not found.")
