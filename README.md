# HR Attrition Dashboard (Power BI + Live Web Preview)

An interactive 3-page **Power BI** dashboard and live **GitHub Pages** web preview analyzing employee turnover across a synthetic dataset of **200 employees**. Built to help HR and managers identify key attrition drivers and take data-backed retention actions.

**Live Web Dashboard:** [https://khushibembulge-ship-it.github.io/hr-attrition-dashboard/](https://khushibembulge-ship-it.github.io/hr-attrition-dashboard/)  
**Repository:** [https://github.com/khushibembulge-ship-it/hr-attrition-dashboard](https://github.com/khushibembulge-ship-it/hr-attrition-dashboard)

---

## Repository Contents

| File | Description |
| :--- | :--- |
| `generate_hr_data.py` | Python script that generates the synthetic 200-employee HR dataset |
| `hr_attrition_data.csv` | Raw employee dataset (CSV format) used by both Power BI and the live web app |
| `hr_attrition_data.xlsx` | Formatted Excel version of the employee dataset |
| `hr_attrition_dashboard.pbix` | Complete Power BI Desktop report with DAX measures, visuals, and drill-through |
| `hr_attrition_dashboard.pdf` | Exported 3-page PDF snapshot of the dashboard for executive review |
| `index.html` | Interactive live web dashboard built with HTML, CSS, JavaScript, and Chart.js |
| `README.md` | Project documentation, DAX measures, insights, and usage guide |

---

## Dashboard Pages (Power BI)

### 1. Dashboard (Executive Overview)
* **KPI Cards:** `Total Employees`, `Attrition Count`, and `Attrition Rate %` powered by custom DAX measures.
* **Attrition by Department:** Clustered Column Chart comparing exits across departments.
* **Attrition by Age Band:** Clustered Bar Chart (`20–29`, `30–39`, `40–49`, `50+`).
* **Attrition by Salary Band:** Donut Chart breaking down exits across `Low`, `Medium`, and `High` salary bands.
* **Interactive Slicers:** Filter all visuals dynamically by **Department** and **Exit Reason**.

### 2. Findings (Manager Summary)
* One-page executive narrative highlighting the top drivers of employee turnover and practical retention recommendations.

### 3. Employee Details (Drill-through Page)
* Right-click any bar or slice on the **Dashboard** page (**Department**, **Age Band**, or **Salary Band**) → **Drill through** → **Employee Details** to inspect the exact employee records behind the metric.
* Includes a **Back arrow** button to return to the overview page (`Ctrl + Click` in Power BI Desktop).

---

## DAX Measures

```dax
Total Employees = COUNTROWS(HR_Data)

Attrition Count = CALCULATE(COUNTROWS(HR_Data), HR_Data[Attrition] = "Yes")

Attrition Rate % = DIVIDE([Attrition Count], [Total Employees], 0)
