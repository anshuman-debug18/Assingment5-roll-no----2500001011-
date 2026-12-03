"""
PYTHON PROGRAMMING ASSIGNMENT 5 - QUESTION 37

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a program to read a file and display only those lines that start with a particular character.
"""

from pathlib import Path
p = Path("text.txt")
if not p.exists(): p.write_text("Python starts here.\nJava starts there.\nProgramming starts now.", encoding="utf-8")
ch = input("Starting character: ")
for line in p.read_text(encoding="utf-8").splitlines():
    if line.startswith(ch): print(line)
