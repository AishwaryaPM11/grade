# grade.py

# Get student's mark
mark = int(input("Enter your mark: "))

# Determine grade
if mark >= 90:
    grade = 'A'
elif mark >= 80:
    grade = 'B'
elif mark >= 70:
    grade = 'C'
elif mark >= 60:
    grade = 'D'
else:
    grade = 'Fail'

print("Grade:", grade)
