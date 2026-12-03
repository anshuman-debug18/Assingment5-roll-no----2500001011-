"""
PYTHON PROGRAMMING ASSIGNMENT 5 - QUESTION 26

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a program to demonstrate opening a file in append and read mode (a+).
"""

from pathlib import Path
p = Path("aplus_demo.txt")
with p.open("a+", encoding="utf-8") as file:
    file.write("Appended text\n")
    file.seek(0)
    print(file.read())
