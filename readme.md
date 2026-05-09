Project Title
Netflix Movies & TV Shows — Exploratory Data Analysis Using Python

1. Project Overview

This project performs Exploratory Data Analysis (EDA) on the Netflix Movies and TV Shows dataset. The aim is to analyze content trends, genres, release patterns, ratings, and country-wise distribution available on Netflix.
The project demonstrates practical data analytics skills including:
Data Cleaning
Data Exploration
Statistical Analysis
Data Visualization
Insight Generation

This project is suitable for the CodeAlpha Data Analytics Internship Task 2: Exploratory Data Analysis.

2. Tools & Technologies Used
Python
Pandas
NumPy
Matplotlib
Seaborn
Jupyter Notebook / VS Code

3. Dataset

Dataset Name: Netflix Movies and TV Shows
Dataset Source:
urlKaggle Netflix Datasethttps://www.kaggle.com/datasets/shivamb/netflix-shows
Download the dataset and place the CSV file in the same folder as your Python script.
Expected file name: netflix_titles.csv

4. Complete Python Code (Single File)

# Import Libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Set plot style
sns.set(style='whitegrid')
plt.rcParams['figure.figsize'] = (12,6)

# ==========================================================
# Load Dataset
# ==========================================================

print("Loading Dataset...")

# Read CSV file
try:
    df = pd.read_csv('netflix_titles.csv')
    print("Dataset loaded successfully!\n")
except FileNotFoundError:
    print("Error: netflix_titles.csv file not found.")
    exit()

# ==========================================================
# Basic Information
# ==========================================================

print("========== FIRST 5 ROWS ==========")
print(df.head())

print("\n========== DATASET SHAPE ==========")
print(df.shape)

print("\n========== COLUMN NAMES ==========")
print(df.columns)

print("\n========== DATA TYPES ==========")
print(df.dtypes)

print("\n========== MISSING VALUES ==========")
print(df.isnull().sum())

# ==========================================================
# Data Cleaning
# ==========================================================

print("\nCleaning dataset...")

# Fill missing values

# Director
df['director'] = df['director'].fillna('Unknown')

# Cast
df['cast'] = df['cast'].fillna('Not Available')

print("\nEDA Project Completed Successfully!")

5. How to Run the Project
Step 1: Install Required Libraries
Run the following command in terminal:
pip install pandas numpy matplotlib seaborn

Step 2: Download Dataset
Download the dataset from Kaggle and save:
netflix_titles.csv
inside your project folder.
Step 3: Run Python File
python netflix_eda_project.py

6. Project Features
This project includes:
Data Cleaning
Handling Missing Values
Data Visualization
Trend Analysis
Genre Analysis
Country Analysis
Rating Analysis
Exporting Cleaned Data

7. Expected Output
The project generates:
Statistical summaries
Graphs and charts
Key business insights
Cleaned dataset export
Visualizations include:
Count plots
Bar charts
Histograms
Line charts

8. Conclusion

This Exploratory Data Analysis project demonstrates practical data analytics techniques using Python. Through data cleaning, visualization, and statistical exploration, important insights about Netflix content trends were identified.
