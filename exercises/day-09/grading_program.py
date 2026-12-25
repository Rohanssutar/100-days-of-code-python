student_scores = {
    'Harry': 88,
    'Ron': 78,
    'Hermione': 95,
    'Draco': 75,
    'Neville': 60
}

student_grades = {}

for student in student_scores:
    scores = student_scores[student]

    if 91 <= scores <= 100:
        student_grades[student] = "Outstanding"
    elif 81 <= scores <= 90:
        student_grades[student] = "Exceeds Expectations"
    elif 71 <= scores <= 80:
        student_grades[student] = "Acceptable"
    else:
        student_grades[student] = "Fail"
        
print(student_grades)