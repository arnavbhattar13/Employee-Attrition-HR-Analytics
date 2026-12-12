from pathlib import Path
import pandas as pd

ROOT = Path(__file__).parent
df = pd.read_csv(ROOT / "data" / "employee_attrition.csv")
df["attrition_flag"] = df["attrition"].map({"Yes": 1, "No": 0})

print(f"Employees: {len(df)}")
print(f"Employees left: {df.attrition_flag.sum()}")
print(f"Overall attrition rate: {df.attrition_flag.mean():.1%}")

print("\nATTRITION RATE BY DEPARTMENT")
print((df.groupby("department").attrition_flag.mean() * 100).round(1).sort_values(ascending=False))

print("\nATTRITION BY OVERTIME")
print((df.groupby("overtime").attrition_flag.mean() * 100).round(1))

print("\nAVERAGE JOB SATISFACTION BY ATTRITION")
print(df.groupby("attrition").job_satisfaction.mean().round(2))

summary = df.groupby("department").agg(
    employees=("employee_id", "count"),
    employees_left=("attrition_flag", "sum"),
    attrition_rate=("attrition_flag", "mean")
).reset_index()
summary["attrition_rate"] = (summary["attrition_rate"] * 100).round(1)
summary.to_csv(ROOT / "data" / "department_attrition_summary.csv", index=False)
print("\nSaved data/department_attrition_summary.csv")
