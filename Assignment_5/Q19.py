"""
PYTHON PROGRAMMING ASSIGNMENT 5 - QUESTION 19

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a program to store the multiplication table of a given number in a text file.
"""

from pathlib import Path
n = int(input("Enter table number: "))
content = "".join(f"{n} x {i} = {n*i}\n" for i in range(1, 11))
Path("multiplication_table.txt").write_text(content, encoding="utf-8")
print(content)
