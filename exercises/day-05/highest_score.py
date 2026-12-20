# Version 1
student_scores = [180, 124, 165, 173, 189, 169, 146]
max_score = 0

for score in student_scores:
    if score > max_score:
        max_score = score

print(f"Max Score is: {max_score}")

# Version 2
student_scores = [180, 124, 165, 173, 189, 169, 146]
max_score = student_scores[0]

for score in student_scores:
    if score > max_score:
        max_score = score

print(f"Max Score is: {max_score}")