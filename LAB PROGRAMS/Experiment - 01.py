import numpy as np
subjects = ["Math", "Science", "English", "History"]
student_scores = np.array([
    [85, 90, 78, 88],
    [92, 81, 85, 79],
    [76, 88, 91, 84],
    [89, 95, 82, 90]
])
average_scores = np.mean(student_scores, axis=0)
highest_index = np.argmax(average_scores)
highest_subject = subjects[highest_index]
highest_avg = average_scores[highest_index]
print("Student Scores (Math, Science, English, History):")
print(student_scores)
print("\nAverage Score for Each Subject:")
for subject, avg in zip(subjects, average_scores):
    print(f"  {subject:<10}: {avg:.2f}")
print(f"\nSubject with Highest Average Score: {highest_subject} ({highest_avg:.2f})")
