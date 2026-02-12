import pandas as pd

# load the file
student_df = pd.read_csv("student.csv")

# create the grade_band column
grade_band_list = []

for grade in student_df["grade"]:
    if grade <= 9:
        grade_band_list.append("Low")
    elif grade <= 14:
        grade_band_list.append("Medium")
    else:
        grade_band_list.append("High")

student_df["grade_band"] = grade_band_list

# group and build the summary table
grouped = student_df.groupby("grade_band")

summary_df = grouped.agg(
    number_of_students=("grade", "count"),
    average_absences=("absences", "mean"),
    internet_percentage=("internet", "mean")  # mean of 0/1 becomes percentage as a decimal
).reset_index()

# convert decimal to percent
summary_df["internet_percentage"] = summary_df["internet_percentage"] * 100

# save the table
summary_df.to_csv("student_bands.csv", index=False)

print(summary_df)