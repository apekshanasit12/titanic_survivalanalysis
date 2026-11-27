# 🚢 Titanic Survival Analysis

## 📌 Project Overview
The **Titanic Survival Analysis** is a Python-based data analysis project that performs **Exploratory Data Analysis (EDA)** on the famous Titanic passenger dataset. The project cleans the data, explores it, and uses visualizations to understand which factors influenced a passenger's chance of survival, such as **gender, passenger class, age, and fare**.

This project is built to demonstrate core **data analysis skills in Python** including **data loading, data cleaning, handling missing values, grouping and aggregation, and data visualization** using **Pandas, Matplotlib, and Seaborn**.

---

## 🎯 Objectives
- Load and explore the Titanic dataset
- Clean the data and handle missing values
- Find the factors that influenced passenger survival
- Create clear visualizations of survival rates by class, gender, age, etc.
- Document findings and assumptions in a simple, readable way

---

## 🛠️ Features
- 📥 Loads the Titanic dataset from a CSV file using Pandas
- 🔍 Displays dataset structure using `head()`, `info()`, and `describe()`
- 🧹 Handles missing values (Age, Embarked, Cabin)
- 📊 Calculates survival rates by gender, passenger class, and age group
- 📈 Creates charts: count plots, bar plots, histograms, and a correlation heatmap
- 📝 Summarizes key insights from the analysis

---

## 📂 Dataset Used
- **Source:** Titanic - Machine Learning from Disaster (Kaggle)
- **Link:** https://www.kaggle.com/c/titanic/data (download `train.csv`)
- **Size:** about 891 rows and 12 columns

Main columns in the dataset:
- **Survived** (0 = No, 1 = Yes)
- **Pclass** (Passenger class: 1, 2, or 3)
- **Name**, **Sex**, **Age**
- **SibSp** (Number of siblings/spouses aboard)
- **Parch** (Number of parents/children aboard)
- **Ticket**, **Fare**, **Cabin**, **Embarked**

---

## 🧠 Concepts Used

### ✅ Python Fundamentals
- Variables & Datatypes
- Object-Oriented Programming (a `TitanicAnalysis` class with methods for each step)
- Importing and using libraries

### ✅ Data Handling with Pandas
- Reading data using `pd.read_csv()`
- Exploring data with `head()`, `info()`, `describe()`, `value_counts()`
- Handling missing values using `isnull()`, `fillna()`, and `dropna()`
- Grouping and aggregating data using `groupby()`
- Creating new columns (e.g., Age Group, Family Size)

### ✅ Data Visualization
- **Matplotlib** for basic charts and customization
- **Seaborn** for count plots, bar plots, histograms, and heatmaps
- Choosing the right chart to explain each finding

---

## 🧾 Program Structure

```
Titanic_Survival_Analysis/
│
├── titanic.csv                  # Dataset downloaded from Kaggle
├── titanic_analysis.py          # Main Python program (or .ipynb notebook)
└── README.md                    # Project documentation
```

---

## ▶️ How to Run the Program
1. Install **Python 3.x** on your system
2. Install the required libraries:

```
pip install pandas matplotlib seaborn
```

3. Download the Titanic dataset from [Kaggle](https://www.kaggle.com/c/titanic/data) and save `train.csv` as `titanic.csv` in the project folder
4. Open terminal / command prompt
5. Navigate to the project folder
6. Run the command:

```
python titanic_analysis.py
```

---

## 🖥️ Sample Console Output
```
Dataset loaded successfully!
Rows: 891, Columns: 12

Missing values before cleaning:
Age         177
Cabin       687
Embarked      2

Missing values after cleaning:
Age           0
Embarked      0

Survival rate by Gender:
female    0.74
male      0.19

Survival rate by Passenger Class:
1    0.63
2    0.47
3    0.24

Charts saved successfully. Analysis complete!
```

> Note: Replace these numbers with the actual output from your own program.

---

## 🔐 Project Flow
1. **Load Data** – Read the Titanic CSV file into a Pandas DataFrame
2. **Explore Data** – Check shape, data types, summary statistics, and missing values
3. **Clean Data** – Fill missing Age values (median), fill missing Embarked values (most common port), and drop the Cabin column because most of its values are missing
4. **Analyze Data** – Calculate survival rates by gender, class, age group, and family size
5. **Visualize Data** – Create charts to show the patterns clearly
6. **Conclude** – Summarize the key insights found in the data

---

## 📊 Visualizations Created
- Overall survival count (Survived vs Not Survived)
- Survival rate by **Gender**
- Survival rate by **Passenger Class**
- **Age distribution** of passengers (histogram), split by survival
- Survival rate by **Age Group** (Child, Teen, Adult, Senior)
- Survival rate by **Embarked** port
- **Correlation heatmap** of numeric columns

---

## 💡 Key Insights
- 👩 **Women had a much higher survival rate than men**, which matches the "women and children first" rule.
- 🎫 **First-class passengers survived more** than second- and third-class passengers.
- 👶 **Children had a better chance of survival** than adults.
- 💰 Passengers who paid **higher fares** were more likely to survive, which is linked to passenger class.

> Note: Update these points based on the results of your own charts and calculations.

---

## 📌 Assumptions
- Missing **Age** values were filled with the **median age** so that extreme values do not affect the result.
- Missing **Embarked** values (only 2) were filled with the **most frequent port**.
- The **Cabin** column was **dropped** because more than 75% of its values were missing.
- Passengers were grouped into age groups: Child (0–12), Teen (13–19), Adult (20–59), Senior (60+).
- The dataset is treated as a representative sample of passengers and is used only for learning purposes.

---

## 🚀 Future Enhancements
- Build a **machine learning model** (e.g., Logistic Regression) to predict survival
- Create **interactive charts** using Plotly
- Add feature engineering such as passenger title (Mr, Mrs, Miss) extracted from names
- Build a simple dashboard using **Streamlit**

---

## 👨‍💻 Author
Python Developer | apeksha

---

## 📄 License
This project is created for **educational purposes** and is free to use and modify.

---

✨ *Happy Coding!* ✨
