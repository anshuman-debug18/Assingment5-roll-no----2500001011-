"""
PYTHON PROGRAMMING ASSIGNMENT 5 - QUESTION 11

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a program to create a new text file and write a welcome message into it.
"""

from pathlib import Path
Path("welcome.txt").write_text("Welcome to Python file handling!\n", encoding="utf-8")
print("Created welcome.txt")
