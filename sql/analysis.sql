-- Import employee_attrition.csv into a MySQL table named employees.
SELECT department, COUNT(*) AS employee_count,
       SUM(attrition = 'Yes') AS employees_left,
       ROUND(100 * AVG(attrition = 'Yes'), 1) AS attrition_rate_pct
FROM employees GROUP BY department ORDER BY attrition_rate_pct DESC;

SELECT overtime, COUNT(*) AS employees,
       ROUND(100 * AVG(attrition = 'Yes'), 1) AS attrition_rate_pct
FROM employees GROUP BY overtime;

SELECT attrition, ROUND(AVG(job_satisfaction), 2) AS avg_satisfaction
FROM employees GROUP BY attrition;
