"""
PYTHON PROGRAMMING ASSIGNMENT 5 - QUESTION 22

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a program to demonstrate opening a file in write mode (w).
"""

from pathlib import Path
with Path("write_mode.txt").open("w", encoding="utf-8") as file: file.write("This file was opened in write mode.\n")
print("Data written.")
