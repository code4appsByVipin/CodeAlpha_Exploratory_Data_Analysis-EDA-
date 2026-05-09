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