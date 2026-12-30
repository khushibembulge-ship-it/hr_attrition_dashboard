import random
import pandas as pd

random.seed(42)

departments = ["Engineering", "Sales", "HR", "Operations", "Finance"]
roles = {
    "Engineering": ["Software Engineer", "QA Analyst", "DevOps Engineer"],
    "Sales": ["Account Executive", "Sales Rep", "SDR"],
    "HR": ["HR Executive", "Recruiter", "HRBP"],
    "Operations": ["Ops Coordinator", "Logistics Analyst", "Ops Manager"],
    "Finance": ["Accountant", "Financial Analyst", "Billing Specialist"],
}
first_names = ["Aarav", "Diya", "Rohan", "Ananya", "Karthik", "Sneha", "Vikram", "Priya", "Arjun", "Meera", "Rahul", "Kavya", "Siddharth", "Neha", "Aditya", "Pooja"]
last_names = ["Sharma", "Nair", "Patel", "Rao", "Reddy", "Iyer", "Verma", "Desai", "Kulkarni", "Menon"]

rows = []
for i in range(1, 201):
    dept = random.choice(departments)
    age = random.randint(22, 58)
    if age < 30:
        age_band = "20-29"
    elif age < 40:
        age_band = "30-39"
    elif age < 50:
        age_band = "40-49"
    else:
        age_band = "50+"

    salary_band = random.choices(["Low", "Medium", "High"], weights=[0.4, 0.4, 0.2])[0]
    salary = (
        random.randint(300000, 550000) if salary_band == "Low"
        else random.randint(600000, 1100000) if salary_band == "Medium"
        else random.randint(1200000, 2200000)
    )
    tenure = round(random.uniform(0.5, 10.0), 1)
    satisfaction = random.randint(1, 5)

    # Realistic attrition probabilities: higher in Sales/Operations, Low salary, and 20-29 age band
    prob = 0.08
    if dept in ["Sales", "Operations"]:
        prob += 0.14
    if salary_band == "Low":
        prob += 0.16
    if age_band == "20-29":
        prob += 0.10
    if satisfaction <= 2:
        prob += 0.15

    attrition = "Yes" if random.random() < prob else "No"
    reason = random.choice(["Better Pay", "Career Growth", "Work-Life Balance", "Relocation", "Manager Issues"]) if attrition == "Yes" else "Active"

    rows.append({
        "Employee_ID": f"EMP-{1000 + i}",
        "Employee_Name": f"{random.choice(first_names)} {random.choice(last_names)}",
        "Department": dept,
        "Job_Role": random.choice(roles[dept]),
        "Age": age,
        "Age_Band": age_band,
        "Salary_INR": salary,
        "Salary_Band": salary_band,
        "Tenure_Years": tenure,
        "Job_Satisfaction": satisfaction,
        "Attrition": attrition,
        "Exit_Reason": reason,
    })

df = pd.DataFrame(rows)
df.to_csv("hr_attrition_data.csv", index=False)
df.to_excel("hr_attrition_data.xlsx", index=False)

total = len(df)
left = (df["Attrition"] == "Yes").sum()
print(f"Created hr_attrition_data.csv and .xlsx | Total: {total} | Left: {left} | Rate: {left/total*100:.1f}%")