"""
PYTHON PROGRAMMING ASSIGNMENT 5 - QUESTION 25

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a program to demonstrate opening a file in write and read mode (w+).
"""

from pathlib import Path
p = Path("wplus_demo.txt")
with p.open("w+", encoding="utf-8") as file:
    file.write("Write and read mode")
    file.seek(0)
    print(file.read())
