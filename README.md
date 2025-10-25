                                                          NETFLIX MOVIES DATA ANALYSIS 🎬📊

## Project Overview
This repository contains the complete data analysis project focused on understanding movie trends, audience reception, and content metrics, presented under the context of a Netflix-style analysis.

The project involves extensive data cleaning, processing, and Exploratory Data Analysis (EDA) on a database of film releases, popularity scores, and audience vote averages to uncover key insights into content strategy.

## Dataset

The analysis utilizes a custom movie database CSV file, which was cleaned and processed to resolve data types, handle multi-genre entries, and categorize continuous rating scores.

## Analysis Objectives & Key Questions Answered

The primary goal of this analysis was to answer the following questions:

### 1. Data Cleaning and Preparation

* **Release Date:** The `Release_Date` column was cast to datetime and then converted to extract only the year value (e.g., 2021, 2022).
* **Irrelevant Columns:** `Overview`, `Original_Language`, and `Poster_Url` columns were dropped as they were deemed not useful for the analysis.
* **Rating Categorization:** The continuous `Vote_Average` column was categorized into four discrete groups: 'not\_popular', 'below\_avg', 'average', and 'popular.
* **Genre Handling:** The comma-separated values in the `Genre` column were split into lists and the DataFrame was 'exploded' to ensure each row contained only one genre, facilitating accurate counting and analysis.

### 2. Key Findings

The following insights were derived from the cleaned dataset.

#### Q1: What is the most frequent genre in the dataset?
* The most frequent genre is **Drama**, appearing 3,715 times and accounting for more than 14% of the genre listings.
#### Q2: What genres has highest votes?
* Overall, 25.5% of the entries fall into the **popular** vote category (6520 rows).
* **Drama** was identified as the genre with the highest number of popular movies.

#### Q3: What movie got the highest popularity?
* The movie with the highest popularity rate is **Spider-Man: No Way Home** (Popularity: 5083.954).
* Its genres are **Action, Adventure,** and **Science Fiction**
#### Q4: What movie got the lowest popularity?
* The lowest popularity rate (13.354) was shared by two movies in the final dataset:
    * **The United States vs. Billie Holiday**, with genres: **Music, Drama,** and **History**.
    * **Threads**, with genres: **War, Drama,** and **Science Fiction**.

#### Q5: Which year has the most filmmed movies?
* The year with the highest filming rate in the dataset is **2020**.

## Technologies Used

* **Python**
* **Pandas** (for data manipulation and cleaning)
* **NumPy** (imported, likely for numerical operations) 
* **Matplotlib** (for visualization)
* **Seaborn** (for statistical visualizations)

## Repository contents ( I have uploaded all the content)
**Raw Dataset:** The original raw CSV file used for the analysis, containing uncleaned movie records, popularity scores, and vote data.
**Final Python Project File:** The Python script/notebook containing all the code for data loading, cleaning, transformation, and visualization (using Pandas, Matplotlib, and Seaborn).


