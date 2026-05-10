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

# Country
df['country'] = df['country'].fillna('Unknown')

# Rating
df['rating'] = df['rating'].fillna('Not Rated')

# Date added
df['date_added'] = df['date_added'].fillna('Unknown')

# Drop rows where release year is missing
df.dropna(subset=['release_year'], inplace=True)

print("Dataset cleaned successfully!\n")

# ==========================================================
# Exploratory Data Analysis
# ==========================================================

# ----------------------------------------------------------
# 1. Movies vs TV Shows
# ----------------------------------------------------------

print("========== CONTENT TYPE DISTRIBUTION ==========")
print(df['type'].value_counts())
plt.figure(figsize=(8,5))
sns.countplot(data=df, x='type')
plt.title('Movies vs TV Shows on Netflix')
plt.xlabel('Type')
plt.ylabel('Count')
plt.show()

# ----------------------------------------------------------
# 2. Top 10 Countries
# ----------------------------------------------------------

top_countries = df['country'].value_counts().head(10)

print("\n========== TOP 10 COUNTRIES ==========")
print(top_countries)

plt.figure(figsize=(12,6))
sns.barplot(x=top_countries.index, y=top_countries.values)
plt.title('Top 10 Countries Producing Netflix Content')
plt.xlabel('Country')
plt.ylabel('Number of Shows')
plt.xticks(rotation=45)
plt.show()
# ----------------------------------------------------------
# 3. Release Year Analysis
# ----------------------------------------------------------

plt.figure(figsize=(14,6))
sns.histplot(df['release_year'], bins=30, kde=True)
plt.title('Distribution of Release Years')
plt.xlabel('Release Year')
plt.ylabel('Count')
plt.show()

# ----------------------------------------------------------
# 4. Ratings Analysis
# ----------------------------------------------------------

rating_counts = df['rating'].value_counts().head(10)

print("\n========== CONTENT RATINGS ==========")
print(rating_counts)

plt.figure(figsize=(12,6))
sns.barplot(x=rating_counts.index, y=rating_counts.values)
plt.title('Most Common Ratings on Netflix')
plt.xlabel('Rating')
plt.ylabel('Count')
plt.xticks(rotation=45)
plt.show()

# ----------------------------------------------------------
# 5. Most Common Genres
# ----------------------------------------------------------

# Split genres
genres = df['listed_in'].str.split(', ', expand=True).stack()

genre_counts = genres.value_counts().head(10)

print("\n========== TOP 10 GENRES ==========")
print(genre_counts)

plt.figure(figsize=(12,6))
sns.barplot(x=genre_counts.values, y=genre_counts.index)
plt.title('Top 10 Genres on Netflix')
plt.xlabel('Count')
plt.ylabel('Genre')
plt.show()

# ----------------------------------------------------------
# 6. Content Added Over Time
# ----------------------------------------------------------

# Convert date_added to datetime

df['date_added'] = pd.to_datetime(df['date_added'], errors='coerce')

# Extract year

df['year_added'] = df['date_added'].dt.year

content_by_year = df['year_added'].value_counts().sort_index()

plt.figure(figsize=(14,6))
content_by_year.plot(kind='line', marker='o')
plt.title('Netflix Content Added Over Years')
plt.xlabel('Year')
plt.ylabel('Number of Shows Added')
plt.grid(True)
plt.show()

# ==========================================================
# Key Insights
# ==========================================================

print("\n========== KEY INSIGHTS ==========")

print("1. Netflix contains more movies than TV shows.")
print("2. The United States produces the highest Netflix content.")
print("3. Most content was added after 2015.")
print("4. Drama and International genres dominate Netflix.")
print("5. TV-MA is one of the most common ratings.")

# ==========================================================
# Export Cleaned Dataset
# ==========================================================

cleaned_file = 'cleaned_netflix_data.csv'
df.to_csv(cleaned_file, index=False)

print(f"\nCleaned dataset exported as: {cleaned_file}")

# ==========================================================
# End of Project
# ==========================================================

print("\nEDA Project Completed Successfully!")
