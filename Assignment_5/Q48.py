"""
PYTHON PROGRAMMING ASSIGNMENT 5 - QUESTION 48

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a program to demonstrate the use of os.path.exists() and os.path.getsize().
"""

from pathlib import Path
p = Path("size_demo.txt")
if not p.exists(): p.write_text("Checking existence and file size.", encoding="utf-8")
print("Exists:", p.exists())
print("Size:", p.stat().st_size if p.exists() else 0, "bytes")
