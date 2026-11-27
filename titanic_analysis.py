# Titanic Survival Analysis
# Beginner project: EDA on the Titanic dataset using Pandas, Matplotlib and Seaborn

import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ---------------------------------------------------
# Step 1: Load the data
# ---------------------------------------------------
# NOTE: titanic_sample.csv is a made-up (synthetic) practice file.
# If you download the real Kaggle file, save it as train.csv and
# change the file name below.
file_name = "titanic_sample.csv"

print("Loading Titanic dataset...")

# check that the file is there before reading it
if not os.path.exists(file_name):
    print("Could not find", file_name, "- put it in the same folder as this program.")
    exit()

df = pd.read_csv(file_name)

print("Dataset shape:", df.shape)
print()
print("First 5 rows:")
print(df.head())
print()

# make a folder to save the charts
if not os.path.exists("visualizations"):
    os.mkdir("visualizations")

# set a nice style for all the charts
sns.set_style("whitegrid")

# ---------------------------------------------------
# Step 2: Look at the data
# ---------------------------------------------------
print("Column info:")
df.info()
print()

print("Summary statistics:")
print(df.describe())
print()

print("Missing values before cleaning:")
missing = df.isnull().sum()
print(missing[missing > 0])
print()

# ---------------------------------------------------
# Step 3: Clean the data
# ---------------------------------------------------
print("Cleaning data...")

# Age has missing values, so fill them with the median age
median_age = df["Age"].median()
df["Age"] = df["Age"].fillna(median_age)

# Embarked has only 2 missing values, fill with the most common port
most_common_port = df["Embarked"].mode()[0]
df["Embarked"] = df["Embarked"].fillna(most_common_port)

# Cabin has too many missing values, so drop the column
df = df.drop(columns=["Cabin"])

# remove duplicate rows (if there are any)
df = df.drop_duplicates()

print("Missing values after cleaning:", df.isnull().sum().sum())
print()

# ---------------------------------------------------
# Step 4: Make some new columns (feature engineering)
# ---------------------------------------------------

# family size = siblings/spouse + parents/children + the passenger himself
df["FamilySize"] = df["SibSp"] + df["Parch"] + 1

# put ages into groups
df["AgeGroup"] = pd.cut(
    df["Age"],
    bins=[0, 12, 19, 59, 120],
    labels=["Child", "Teen", "Adult", "Senior"]
)

# get the title (Mr, Mrs, Miss...) from the name
df["Title"] = df["Name"].str.extract(r" ([A-Za-z]+)\.", expand=False)
df["Title"] = df["Title"].replace(["Mlle", "Ms"], "Miss")
df["Title"] = df["Title"].replace("Mme", "Mrs")

# keep only the common titles, put the rest in "Other"
common_titles = ["Mr", "Mrs", "Miss", "Master"]
df["Title"] = df["Title"].apply(lambda t: t if t in common_titles else "Other")

# ---------------------------------------------------
# Step 5: Survival rates (numbers)
# ---------------------------------------------------
overall = df["Survived"].mean() * 100
print("Overall survival rate: {:.2f}%".format(overall))
print()

print("Survival rate by gender:")
print((df.groupby("Sex")["Survived"].mean() * 100).round(2))
print()

print("Survival rate by passenger class:")
print((df.groupby("Pclass")["Survived"].mean() * 100).round(2))
print()

print("Survival rate by age group:")
print((df.groupby("AgeGroup", observed=True)["Survived"].mean() * 100).round(2))
print()

print("Survival rate by embarkation port:")
print((df.groupby("Embarked")["Survived"].mean() * 100).round(2))
print()

print("Survival rate by family size:")
print((df.groupby("FamilySize")["Survived"].mean() * 100).round(2))
print()

print("Survival rate by title:")
print((df.groupby("Title")["Survived"].mean() * 100).round(2))
print()

# ---------------------------------------------------
# Step 6: Charts
# ---------------------------------------------------
print("Making charts...")

# Chart 1: how many survived and died
plt.figure(figsize=(6, 4))
sns.countplot(x="Survived", data=df)
plt.title("Number of Passengers: Survived vs Not Survived")
plt.xlabel("Survived (0 = No, 1 = Yes)")
plt.ylabel("Count")
plt.savefig("visualizations/1_survival_count.png")
plt.close()

# Chart 2: survival by gender
plt.figure(figsize=(6, 4))
sns.barplot(x="Sex", y="Survived", data=df)
plt.title("Survival Rate by Gender")
plt.ylabel("Survival Rate")
plt.savefig("visualizations/2_survival_by_gender.png")
plt.close()

# Chart 3: survival by passenger class
plt.figure(figsize=(6, 4))
sns.barplot(x="Pclass", y="Survived", data=df)
plt.title("Survival Rate by Passenger Class")
plt.xlabel("Passenger Class")
plt.ylabel("Survival Rate")
plt.savefig("visualizations/3_survival_by_class.png")
plt.close()

# Chart 4: survival by gender and class together
plt.figure(figsize=(7, 4))
sns.barplot(x="Pclass", y="Survived", hue="Sex", data=df)
plt.title("Survival Rate by Class and Gender")
plt.xlabel("Passenger Class")
plt.ylabel("Survival Rate")
plt.savefig("visualizations/4_survival_class_gender.png")
plt.close()

# Chart 5: age distribution
plt.figure(figsize=(7, 4))
sns.histplot(df["Age"], bins=30, kde=True)
plt.title("Age Distribution of Passengers")
plt.xlabel("Age")
plt.ylabel("Count")
plt.savefig("visualizations/5_age_distribution.png")
plt.close()

# Chart 6: survival by age group
plt.figure(figsize=(6, 4))
sns.barplot(x="AgeGroup", y="Survived", data=df)
plt.title("Survival Rate by Age Group")
plt.xlabel("Age Group")
plt.ylabel("Survival Rate")
plt.savefig("visualizations/6_survival_by_age_group.png")
plt.close()

# Chart 7: age for survivors and non survivors (box plot)
plt.figure(figsize=(6, 4))
sns.boxplot(x="Survived", y="Age", data=df)
plt.title("Age of Survivors vs Non Survivors")
plt.xlabel("Survived (0 = No, 1 = Yes)")
plt.savefig("visualizations/7_age_boxplot.png")
plt.close()

# Chart 8: survival by embarkation port
plt.figure(figsize=(6, 4))
sns.barplot(x="Embarked", y="Survived", data=df)
plt.title("Survival Rate by Embarkation Port")
plt.xlabel("Port (C = Cherbourg, Q = Queenstown, S = Southampton)")
plt.ylabel("Survival Rate")
plt.savefig("visualizations/8_survival_by_port.png")
plt.close()

# Chart 9: survival by family size
plt.figure(figsize=(8, 4))
sns.barplot(x="FamilySize", y="Survived", data=df)
plt.title("Survival Rate by Family Size")
plt.xlabel("Family Size")
plt.ylabel("Survival Rate")
plt.savefig("visualizations/9_survival_by_family_size.png")
plt.close()

# Chart 10: survival by title
plt.figure(figsize=(7, 4))
sns.barplot(x="Title", y="Survived", data=df)
plt.title("Survival Rate by Title")
plt.ylabel("Survival Rate")
plt.savefig("visualizations/10_survival_by_title.png")
plt.close()

# Chart 11: fare for each class (box plot)
plt.figure(figsize=(6, 4))
sns.boxplot(x="Pclass", y="Fare", data=df)
plt.title("Fare by Passenger Class")
plt.xlabel("Passenger Class")
plt.savefig("visualizations/11_fare_by_class.png")
plt.close()

# Chart 12: correlation heatmap
number_columns = ["Survived", "Pclass", "Age", "SibSp", "Parch", "Fare", "FamilySize"]
correlation = df[number_columns].corr()

plt.figure(figsize=(8, 6))
sns.heatmap(correlation, annot=True, cmap="coolwarm", fmt=".2f")
plt.title("Correlation Heatmap")
plt.tight_layout()
plt.savefig("visualizations/12_correlation_heatmap.png")
plt.close()

print("Charts saved in the 'visualizations' folder.")
print()

# ---------------------------------------------------
# Step 7: Key findings
# ---------------------------------------------------
female_rate = df[df["Sex"] == "female"]["Survived"].mean() * 100
male_rate = df[df["Sex"] == "male"]["Survived"].mean() * 100
first_rate = df[df["Pclass"] == 1]["Survived"].mean() * 100
third_rate = df[df["Pclass"] == 3]["Survived"].mean() * 100
child_rate = df[df["AgeGroup"] == "Child"]["Survived"].mean() * 100

print("Key Findings:")
print("1. Overall, {:.1f}% of the passengers survived.".format(overall))

# the words change depending on what the numbers show
if female_rate > male_rate:
    print("2. Women survived more ({:.1f}%) than men ({:.1f}%).".format(female_rate, male_rate))
else:
    print("2. Men survived more ({:.1f}%) than women ({:.1f}%).".format(male_rate, female_rate))

if first_rate > third_rate:
    print("3. 1st class passengers had a higher survival rate ({:.1f}%) than 3rd class ({:.1f}%).".format(first_rate, third_rate))
else:
    print("3. 3rd class passengers had a higher survival rate ({:.1f}%) than 1st class ({:.1f}%).".format(third_rate, first_rate))

if child_rate > overall:
    print("4. Children survived more than average ({:.1f}% vs {:.1f}%).".format(child_rate, overall))
else:
    print("4. Children did not survive more than average ({:.1f}% vs {:.1f}%).".format(child_rate, overall))
print("5. Check the family size and title charts to see more patterns.")
print()

print("Analysis complete. Thank you for using the Titanic Survival Analysis!")
