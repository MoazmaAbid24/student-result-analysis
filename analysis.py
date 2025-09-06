import pandas as pd

# Load CSV file
df = pd.read_csv("results.csv")

# Group by student (Name + RollNo), then calculate total & percentage
student_results = (
    df.groupby(["Name", "RollNo"])["Marks"]
    .agg(["sum"])
    .reset_index()
)

# Rename column
student_results.rename(columns={"sum": "TotalMarks"}, inplace=True)

# Assume each student has 3 subjects → max marks = 300
student_results["Percentage"] = (student_results["TotalMarks"] / 300) * 100

# Assign Grade
def calculate_grade(percentage):
    if percentage >= 90:
        return "A"
    elif percentage >= 80:
        return "B"
    elif percentage >= 70:
        return "C"
    elif percentage >= 60:
        return "D"
    else:
        return "Fail"

student_results["Grade"] = student_results["Percentage"].apply(calculate_grade)

# Sort by percentage (descending)
sorted_results = student_results.sort_values(by="Percentage", ascending=False)

# Display top 5 students
print("===== Top 5 Students by Percentage =====")
print(sorted_results.head(5))

# Save final results to new CSV
sorted_results.to_csv("final_results.csv", index=False)

print("\n✅ Analysis complete! Results saved to final_results.csv")
