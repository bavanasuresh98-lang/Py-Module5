# Pandas Program - Join Two DataFrames Along Rows
import pandas as pd

student_data1 = pd.DataFrame({
    "student_id": ["S1", "S2", "S3"],
    "name": ["Arun", "Kiran", "Meera"],
    "marks": [88, 76, 92],
})

student_data2 = pd.DataFrame({
    "student_id": ["S4", "S5", "S6"],
    "name": ["Priya", "Vikram", "Divya"],
    "marks": [84, 91, 79],
})

combined_data = pd.concat([student_data1, student_data2], axis=0, ignore_index=True)

print("Student DataFrame 1:")
print(student_data1)
print("\nStudent DataFrame 2:")
print(student_data2)
print("\nCombined DataFrame (joined along rows):")
print(combined_data)
