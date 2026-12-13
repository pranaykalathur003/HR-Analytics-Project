# HR Analytics Project Using Python

## Project Overview

This project explores employee attrition using Python and data analytics techniques. The objective is to identify workforce patterns, investigate factors associated with employee attrition, and provide data-driven employee retention recommendations.

## Tools and Technologies

- Python
- Pandas
- Matplotlib
- Seaborn
- Git and GitHub

## Dataset Overview

- Original records: 1,535
- Cleaned records: 1,500
- Duplicate records removed: 35
- Employees who stayed: 1,179
- Employees who left: 321
- Overall attrition rate: 21.40%

## Project Workflow

### 1. Data Understanding

- Examined dataset dimensions and data types.
- Identified missing values and duplicate records.
- Investigated inconsistent categories and unusual numerical values.
- Explored employee attrition distribution.

### 2. Data Cleaning

- Removed duplicate records.
- Standardized categorical values.
- Handled invalid numerical values.
- Flagged suspicious income records for further review.
- Preserved missing values where reliable replacements were unavailable.
- Exported the cleaned dataset.

### 3. Exploratory Data Analysis

- Department-wise attrition analysis.
- Overtime and attrition analysis.
- Job satisfaction analysis.
- Age group analysis using `pd.cut()`.
- Combined factor analysis using multi-column grouping.

### 4. Data Visualization

- Bar charts
- Subplots
- Percentage labels
- Seaborn heatmaps
- Comparative visual analysis

## Key Business Findings

| Factor | Finding |
|---|---|
| Overall attrition | 21.40% |
| Human Resources | Highest department attrition rate of 30.38% |
| Employees working overtime | 31.53% attrition rate |
| Employees without overtime | 17.87% attrition rate |
| Job satisfaction level 3 | Lowest satisfaction-group attrition rate of 18.09% |
| Age group 25–34 | Highest age-group attrition rate of 23.63% |
| Overtime with satisfaction level 1 | Highest combined attrition rate of 38.78% |

## Business Recommendations

- Review employee workloads and reduce excessive overtime where appropriate.
- Investigate the higher attrition rate within the Human Resources department.
- Explore targeted retention strategies for employees aged 25–34.
- Investigate multiple workforce factors rather than relying on job satisfaction alone.

## Skills Demonstrated

- Data cleaning and preprocessing
- Missing value handling
- Data quality validation
- Exploratory data analysis
- Pandas filtering and aggregation
- Multi-column grouping
- Numerical categorization
- Data visualization
- Business problem-solving
- Analytical storytelling

## Installation

Install the required Python libraries:

```bash
pip install pandas matplotlib seaborn openpyxl
```

## Project Execution

Run the Python scripts in the following order:

```bash
python data_understanding_python.py
python data_cleaning_python_part_p2.py
python data_visualization_python_part2_p2.py
```

## Project Limitations

This project uses a synthetic HR dataset for educational and portfolio purposes. The findings represent observed associations and do not establish causal relationships. Records with missing grouping information are excluded from the relevant group-level comparisons.

## Conclusion

This project demonstrates how Python can transform raw workforce data into meaningful business insights through data cleaning, exploratory analysis, visualization and analytical interpretation.

## Author

**Kalathur Pranay**

Aspiring Data Analyst | Python | SQL | Excel | Power BI
