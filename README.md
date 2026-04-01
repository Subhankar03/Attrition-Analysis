# Attrition Analysis

## Project Overview

This project focuses on analyzing employee attrition using synthetic HR data. Using a structured dataset containing demographic, occupational, and compensation details, the analysis explores key factors that influence an employee's decision to leave the company—such as age, salary slab, job role, and years at the company.

The project was implemented using **Power BI** to build an interactive dashboard and visualize structural insights. The underlying dataset (`HR_Analytics.csv`) provides comprehensive attributes like `AgeGroup`, `Department`, `JobRole`, `MonthlyIncome`, and `JobSatisfaction`.

## Objective

* Understand how various demographic and professional features affect employee turnover
* Perform exploratory data analysis to uncover trends and identify high-risk groups for attrition
* Build an interactive dashboard to visualize attrition rates across multiple dimensions
* Highlight key drivers of attrition to assist HR in targeted retention strategy planning

## Methodology

* Loaded and explored the synthetic HR attrition dataset comprising over 1,400 employee records
* Created calculated metrics (KPIs) such as Total Employees, Average Years at Company, Average Age, and overall Attrition Rate
* Grouped continuous variables into categorical buckets (e.g., `AgeGroup`, `SalarySlab`) for segmented trend analysis
* Designed an interactive Power BI dashboard featuring high-level filters for distinct departments (Human Resources, Research & Development, Sales)
* Developed visual transformations covering attrition by age, gender, education, salary, job role/satisfaction, and tenure

## Key Visualizations

* **KPI Cards** showing Total Employees (1,407), Average Years (7.0), Average Age (37), and an overall Attrition Rate of 16.0%
* **Matrix table** breaking down attrition counts by `JobRole` and `Job Satisfaction` levels
* **Donut chart** displaying the distribution of attrition across different Education fields
* **Column and Bar charts** highlighting attrition hotspots segmented by Age groups and Salary slabs
* **Line chart** illustrating the direct relationship between Years at Company and attrition frequency
* **Proportional chart** showing the breakdown of attrition by Gender

## Key Takeaways

* **Overall Attrition:** The company experiences a baseline attrition rate of **16.0%** (225 out of 1,407 employees leaving).
* **Age Factor:** Employees in the **26-35 age group** represent the highest flight risk by a significant margin (108 attrition cases).
* **Compensation Impact:** A vast majority of turnover (153 out of 225) occurs in the lowest salary bracket (**Upto 5k**), indicating compensation as a primary driver.
* **Tenure:** Attrition peaks sharply at **1 year of service** (55 employees) before declining steadily as employees gain tenure.
* **Job Role & Satisfaction:** **Laboratory Technicians** (62) and **Sales Executives** (57) experience the highest absolute turnover. Interestingly, attrition isn't strictly tied to low satisfaction, as a high number of leaving employees reported a satisfaction score of 3 or 4.
* **Education & Gender:** Employees with educational backgrounds in **Life Sciences (39%)** and **Medical (27%)** report higher attrition frequencies. **Male** employees (144) account for more attrition volumes compared to females (81).

## Conclusion

This project demonstrates an effective approach to tracking and understanding workforce turnover using Power BI. By pinpointing structural pain points—such as early tenure drop-offs (1 year), low-salary bracket vulnerabilities (Upto 5k), and highly susceptible age groups (26-35)—HR departments can formulate targeted, proactive retention policies. For example, focusing interventions on career progression and compensation recalibration for employees in their first two years could substantially reduce the 16.0% attrition rate and retain key talent.
