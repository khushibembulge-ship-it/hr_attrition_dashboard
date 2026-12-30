# HR Attrition Dashboard (Power BI)

An interactive 3-page Power BI dashboard analyzing employee turnover across a synthetic dataset of **200 employees** to identify key attrition drivers and recommend retention actions.

## Repository Contents

| File | Description |
| :--- | :--- |
| `generate_hr_data.py` | Python script used to generate the synthetic 200-employee HR dataset |
| `hr_attrition_data.csv` | Raw employee dataset (CSV format) |
| `hr_attrition_data.xlsx` | Excel version of the employee dataset |
| `hr_attrition_dashboard.pbix` | Complete Power BI Desktop report with DAX measures, visuals, and drill-through |
| `hr_attrition_dashboard.pdf` | Exported PDF snapshot of all 3 dashboard pages for managers |

## Dashboard Pages

### 1. Dashboard (Overview)
* **KPI Cards:** `Total Employees`, `Attrition Count`, and `Attrition Rate %` (built with custom DAX measures).
* **Attrition by Department:** Clustered Column Chart comparing exits across departments.
* **Attrition by Age Band:** Clustered Bar Chart (`20-29`, `30-39`, `40-49`, `50+`).
* **Attrition by Salary Band:** Donut Chart breaking down exits across `Low`, `Medium`, and `High` salary bands.
* **Interactive Slicers:** Filter the entire dashboard dynamically by **Department** and **Exit Reason**.

### 2. Findings (Executive Summary)
* Concise manager summary highlighting the primary drivers of attrition (Department, Salary Band, Age Group, and Job Satisfaction) and actionable retention recommendations.

### 3. Employee Details (Drill-through)
* Right-click any bar or slice on the **Dashboard** page (**Department**, **Age Band**, or **Salary Band**) → **Drill through** → **Employee Details** to inspect the exact employee records behind the numbers.
* Includes a **Back arrow** button to return to the main dashboard.

## DAX Measures Used

```dax
Total Employees = COUNTROWS(HR_Data)

Attrition Count = CALCULATE(COUNTROWS(HR_Data), HR_Data[Attrition] = "Yes")

Attrition Rate % = DIVIDE([Attrition Count], [Total Employees], 0)
