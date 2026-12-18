# School Dropout Analysis in India

### State/UT-wise Study (2022–23 to 2023–24)

## Project Overview

This project examines school dropout rates across Indian States and Union Territories using UDISE+ data for the academic years 2022–23 and 2023–24.

The analysis explores differences across Primary, Upper Primary and Secondary education levels, changes in dropout rates between the two academic years, and gender-wise disparities during 2023–24.

Python, MySQL and Power BI were used to clean, analyse, query and visualise the datasets.

## Project Objectives

- Examine dropout rates across different education levels.
- Compare State/UT-wise dropout patterns between 2022–23 and 2023–24.
- Identify regions with notable increases and decreases in dropout rates.
- Analyse gender differences in dropout rates.
- Present key findings through an interactive Power BI dashboard.

## Data Sources

The project uses two datasets published on India's Open Government Data Platform ([data.gov.in](https://www.data.gov.in/)):

1. State/UT-wise dropout rates by education level for 2022–23 and 2023–24.
2. State/UT-wise dropout rates by education level and gender for 2023–24.

Both datasets cover India and its 36 States and Union Territories.

## Tools and Technologies

- **Python (Pandas):** Data cleaning, exploratory analysis and statistical summaries.
- **MySQL:** Data storage, joining datasets, filtering and analytical queries.
- **Power BI:** Interactive dashboard, charts, comparisons and geographical visualisation.

## Key Findings

- India's secondary dropout rate was 14.1% in 2023–24, compared with 5.2% at the Upper Primary level and 1.9% at the Primary level.
- Bihar (25.6%) and Assam (25.1%) recorded the highest secondary dropout rates.
- West Bengal, Ladakh and Karnataka recorded notable increases in secondary dropout rates compared with the previous academic year.
- Boys had higher secondary dropout rates than girls across all 36 States and Union Territories.
- The largest secondary-level gender gaps were observed in Chhattisgarh (7.6 percentage points), West Bengal (7.3 percentage points) and Ladakh (6.6 percentage points).

## Power BI Dashboard

The interactive dashboard presents:

- National-level dropout rate comparisons.
- State/UT-wise dropout patterns.
- Year-on-year changes.
- Geographical distribution of secondary dropout rates.
- Gender-wise comparisons.

**Dashboard Preview**

![School Dropout Dashboard](powerbi/School_Dropout_Dashboard.png)

## Repository Structure

```text
school-dropout-analysis-india/
│
├── data/
│   ├── Dropout_UDISE.csv
│   └── Gender_2023-2024.csv
│
├── python/
│   └── School_dropout_analysis.py
│
├── sql/
│   └── School_Dropout_Analysis.sql
│
├── powerbi/
│   ├── School_Dropout_Trends_India.pbix
│   └── School_Dropout_Dashboard.png
│
├── School_Dropout_Analysis_Report.pdf
└── README.md
```

## Limitations

- The analysis covers only two academic years for the year-on-year comparison.
- State/UT averages are unweighted and do not account for differences in student population.
- The analysis identifies patterns but does not establish the causes of school dropout.
- State-level data may not reflect differences within individual districts.

## Conclusion

This project demonstrates how Python, MySQL and Power BI can be used together to examine education indicators and identify regional variations and gender disparities in school dropout rates.

The findings provide a data-based perspective on student retention and can contribute to discussions around education policy.

## Author

**Mayuri Barvi**