"""
PYTHON PROGRAMMING ASSIGNMENT 5 - QUESTION 13

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a program to write multiple lines into a file using the writelines() function.
"""

from pathlib import Path
lines = ["Python\n", "Programming\n", "File Handling\n"]
with Path("lines.txt").open("w", encoding="utf-8") as file: file.writelines(lines)
print("Lines written successfully.")
