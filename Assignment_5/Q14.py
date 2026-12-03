"""
PYTHON PROGRAMMING ASSIGNMENT 5 - QUESTION 14

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a program to accept text from the user and store it in a file.
"""

from pathlib import Path
text = input("Enter text to save: ")
Path("user_text.txt").write_text(text, encoding="utf-8")
print("Text saved.")
