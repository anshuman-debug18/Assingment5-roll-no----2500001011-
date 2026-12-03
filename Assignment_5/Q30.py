"""
PYTHON PROGRAMMING ASSIGNMENT 5 - QUESTION 30

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a program to demonstrate the use of close() and check whether a file is closed.
"""

from pathlib import Path
file = open("close_demo.txt", "w", encoding="utf-8")
file.write("Demonstrating close().")
file.close()
print("Is file closed?", file.closed)
