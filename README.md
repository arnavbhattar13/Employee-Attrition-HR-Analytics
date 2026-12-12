# Employee Attrition & HR Analytics
Explore employee turnover patterns by department, overtime, tenure and job satisfaction.

## Run
```powershell
cd 03_Employee_Attrition_HR_Analytics
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python analyze.py
```

## Power BI
Import `data/employee_attrition.csv`. Create cards for employee count and attrition rate; a bar chart for department vs attrition count/rate; a column chart for overtime vs attrition; and slicers for department and job satisfaction.

Dataset is small, synthetic sample data for learning. Do not draw real HR conclusions from it.
