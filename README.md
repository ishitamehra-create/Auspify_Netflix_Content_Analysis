# Netflix Content Type Analysis 📊

A Python-based Exploratory Data Analysis (EDA) project that examines the distribution of Movies and TV Shows in a cleaned Netflix dataset. The project uses data analysis and visualization techniques to identify content patterns and present meaningful insights.

## 📌 Project Overview

This project analyzes Netflix content to understand the distribution of Movies and TV Shows. It calculates content counts and percentages and presents the results through professional visualizations.

The analysis is performed using the cleaned dataset prepared in Task 1 of the Auspify Technologies Data Analysis Using Python Internship.

## 🎯 Project Objectives

- Analyze the distribution of Movies and TV Shows.
- Calculate the total number of titles in each category.
- Compare content proportions using percentages.
- Create clear and informative visualizations.
- Summarize key findings from the dataset.

## 🛠️ Technologies Used

- Python
- Pandas
- Matplotlib
- Seaborn

## 📂 Project Structure

```text
Task_2_Content_Analysis/
│
├── data/
│   └── netflix_cleaned.csv
│
├── outputs/
│   ├── content_distribution.png
│   ├── content_percentage.png
│   └── findings.txt
│
├── notebooks/
│
├── content_analysis.py
└── README.md
```

## 📊 Dataset Overview

- Total Records: 8,790
- Total Columns: 10
- Movies: 6,126
- TV Shows: 2,664

## 📈 Visualizations

### 1. Netflix Content Distribution

This bar chart compares the total number of Movies and TV Shows in the dataset.

![Netflix Content Distribution](outputs/content_distribution.png)

### 2. Netflix Content Percentage Distribution

This donut chart displays the percentage share of Movies and TV Shows.

![Netflix Content Percentage](outputs/content_percentage.png)

## 🔍 Key Findings

- Movies account for **69.69%** of the analyzed dataset.
- TV Shows account for **30.31%** of the analyzed dataset.
- Movies are the dominant content type.
- The dataset contains **3,462 more Movies** than TV Shows.
- Movies exceed TV Shows by **39.38 percentage points**.

## ⚙️ How to Run the Project

### 1. Clone the Repository

```bash
git clone https://github.com/ishitamehra-create/Auspify_Netflix_Content_Analysis.git
 
```

### 2. Navigate to the Project Folder

```bash
cd Task_2_Content_Analysis
```

### 3. Install Required Libraries

```bash
pip install pandas matplotlib seaborn
```

### 4. Run the Python Script

```bash
python content_analysis.py
```

The analysis results will be displayed in the terminal, and the generated charts will be saved in the `outputs` folder.

## 📁 Output Files

- `content_distribution.png` – Bar chart showing content counts.
- `content_percentage.png` – Donut chart showing content proportions.
- `findings.txt` – Summary of key analytical findings.

## 💡 Conclusion

The analysis shows that Movies make up the majority of titles in the analyzed Netflix dataset, representing 69.69% of the total content. TV Shows account for the remaining 30.31%.

The visualizations make the difference between the two content categories easy to understand.

## 👩‍💻 Internship Project

**Organization:** Auspify Technologies  
**Internship:** Data Analysis Using Python  
**Task:** Task 2 – Content Type Analysis Dashboard

---

*Developed as part of the Data Analysis Using Python Internship.*
