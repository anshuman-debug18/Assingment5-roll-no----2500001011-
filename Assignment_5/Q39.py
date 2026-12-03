"""
PYTHON PROGRAMMING ASSIGNMENT 5 - QUESTION 39

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a program to read a file and write its contents into another file in reverse character order.
"""

from pathlib import Path
source, destination = Path("source_reverse.txt"), Path("reverse_chars.txt")
if not source.exists(): source.write_text("Python", encoding="utf-8")
destination.write_text(source.read_text(encoding="utf-8")[::-1], encoding="utf-8")
print(destination.read_text(encoding="utf-8"))
