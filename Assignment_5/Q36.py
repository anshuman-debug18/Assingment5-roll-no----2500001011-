"""
PYTHON PROGRAMMING ASSIGNMENT 5 - QUESTION 36

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a program to find the longest word in a text file.
"""

from pathlib import Path
p = Path("text.txt")
if not p.exists(): p.write_text("Python programming\nfile handling demonstration", encoding="utf-8")
words = p.read_text(encoding="utf-8").split()
print("Longest word =", max(words, key=len) if words else "No words")
