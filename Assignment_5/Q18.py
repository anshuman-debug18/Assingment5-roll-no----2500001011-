"""
PYTHON PROGRAMMING ASSIGNMENT 5 - QUESTION 18

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a program to write student details such as name, roll number and marks into a file.
"""

from pathlib import Path
name = "Anshuman"
roll = 2500001011
marks = 91
Path("student_details.txt").write_text(f"Name: {name}\nRoll: {roll}\nMarks: {marks}\n", encoding="utf-8")
print("Student details saved.")
