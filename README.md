# HR Analytics - Employee Attrition & Retention Project

An end-to-end data analytics project focused on discovering the actual root causes behind employee turnover (attrition). This project covers the full pipeline: data cleaning and preprocessing using **Python**, followed by advanced data modeling and interactive dashboard design using **Power BI**.

## 📊 Project Overview & Core Findings
Instead of just building a generic dashboard, this project drills down into workplace pain points to provide HR leadership with actionable retention strategies. 

Key insights discovered:
* **The Overtime Trap:** While the overall attrition rate sits at **16.12%**, it sharply spikes to **30.53%** for employees frequently working overtime, signaling severe burnout.
* **The 10-KM Rule:** Distance matters. Once an employee's commute exceeds 10 km, turnover rates climb dramatically, reaching up to **42%** at peak distances.
* **Role-Specific Attrition:** Turnover is heavily concentrated in specific roles, led by **Sales Representatives at 39.67%** and Laboratory Technicians at 23.94%.
* **The Promotion Lag:** Discovered high-performing employees (Performance Rating 3 & 4) stuck in the system for **over 10 years without a single promotion**, leading to avoidable talent drain.
* **Young Talent & Culture:** Younger employees (ages 18-29) experiencing low environmental satisfaction show a massive **35.29%** exit rate.

---

## 🛠️ Tech Stack & Workflow

### 1. Data Cleaning & Preprocessing (Python)
The raw dataset (`HR-Employee.csv`) was processed using **Python (Pandas)** to ensure data integrity before modeling. 
* Handled missing values and verified data types.
* Cleaned and standardized text formatting for categorical columns.
* Filtered and prepared target metrics for seamless Power BI integration.
* *The cleaning script can be found in:* `hr_cleaning.py`.

### 2. Data Modeling & Visualization (Power BI)
* Designed a custom, high-end corporate UI/UX dashboard theme optimized for readability.
* Developed advanced **DAX measures** to calculate accurate dynamic Attrition Rates.
* Built a hidden **Interactive Slicer Panel** to allow dynamic filtering by Department, Age Group, and Job Role.
* Implemented cross-filtering across visuals (Scatter plots, Heatmaps, and Combo charts) to map complex relationships like Promotion Lag vs. Monthly Income.

---

## 📂 Project Structure
```text
├── HR-Employee.csv          # Raw HR Dataset
├── hr_cleaning.py           # Python Data Cleaning Script
├── HR_Analytics.pbix        # Power BI Dashboard Project File
└── README.md                # Project Documentation
