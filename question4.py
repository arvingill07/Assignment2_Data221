import pandas as pd

# load the file
student_df = pd.read_csv("student.csv")

# filter the criteria
high_engagement_df = student_df[
    (student_df["studytime"] >= 3) &
    (student_df["internet"] == 1) &
    (student_df["absences"] <= 5)
]

# save to a new csv file
high_engagement_df.to_csv("high_engagement.csv", index=False)

# print how many students were saved
saved_students = len(high_engagement_df)

# average grade of saved students (handle empty case safely)
if saved_students > 0:
    avg_grade = high_engagement_df["grade"].mean()
else:
    avg_grade = 0

print("Students saved:", saved_students)
print("Average grade:", avg_grade)