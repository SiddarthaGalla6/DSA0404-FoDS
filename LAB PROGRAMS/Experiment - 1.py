import numpy as np
student_scores = np.array([
    [85, 90, 78, 88],
    [92, 85, 80, 75],
    [78, 88, 95, 82],
    [88, 92, 85, 90]
])
subjects = ["Math", "Science", "English", "History"]
averages = np.mean(student_scores, axis=0)
for i in range(4):
    print(subjects[i], "Average:", averages[i])
highest_index = np.argmax(averages)
print("Subject with highest average:", subjects[highest_index])
print("Highest average score:", averages[highest_index])
