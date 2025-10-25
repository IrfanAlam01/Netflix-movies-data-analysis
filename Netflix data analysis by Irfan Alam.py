#!/usr/bin/env python
# coding: utf-8

# In[1]:


import numpy as np
import pandas as pd 
import matplotlib.pyplot as plt
import seaborn as sns


# In[21]:


df = pd.read_csv('mymoviedb.csv', lineterminator='\n')
df.head()


# In[22]:


df.info()


# In[25]:


#converting the data ( 'Release date') from object to int
df['Release_Date'] = pd.to_datetime(df['Release_Date'], format='%d-%m-%Y', errors='coerce')
df['Release_Year'] = df['Release_Date'].dt.year
df.info()


# In[26]:


df.head()


# In[27]:


df.describe()


# In[29]:


# making List of column to be dropped
cols = ['Original_Language', 'Poster_Url\r']
# dropping columns and confirming changes
df.drop(cols, axis=1, inplace=True)
df.columns


# In[30]:


df.head()


# In[31]:



def catigorize_col(df, col, labels):
    # catigorizes a certain column based on its quartiles
    # Args:
    # (df) df dataframe we are proccesing
    # (col) str to be catigorized column's name
    # (labels) list list of labels from min to max
    # Returns:
    # (df) df dataframe with the categorized col
    # setting the edges to cut the column accordingly
    edges = [df[col].describe()['min'],
             df[col].describe()['25%'],
             df[col].describe()['50%'],
             df[col].describe()['75%'],
             df[col].describe()['max']]
    df[col] = pd.cut(df[col], edges, labels=labels, duplicates='drop')
    return df


# In[32]:


# define Labels for edges
labels = ['not_popular', 'below_avg', 'average', 'popular']
# categorize column based on Labels and edges
catigorize_col(df, 'Vote_Average', labels)
# confirming changes
df['Vote_Average'].unique()


# In[33]:


df.head()


# In[35]:


df['Vote_Average'].value_counts()


# In[36]:


# dropping NaNs
df.dropna(inplace=True)
# confirming
df.isna().sum()


# In[37]:


#DATA CLEANING:Splitting and Exploding Genres

# split the strings into lists
df['Genre'] = df['Genre'].str.split(', ')
# explode the Lists
df = df.explode('Genre').reset_index(drop=True)
df.head()

 # casting column into category
df['Genre'] = df['Genre'].astype('category')
# confirming changes
df['Genre'].dtypes


# In[38]:


df.info()


# In[40]:


df.nunique()


# In[41]:


# DATA VIZUALIZATION 

# setting up seaborn configurations
sns.set_style('whitegrid')


# In[44]:


#                                    Q1 WHAT IS THE MOST FREQUENT GENRE IN THE DATASET ?

# showing stats. on genre column
df['Genre'].describe()
# visualizing genre column
sns.catplot(y='Genre', data=df, kind='count',
            order=df['Genre'].value_counts().index,
            color='#4287f5')
plt.title('genre column distribution')
plt.show()


# In[ ]:


# we can notice from the above visual that DRAMA genre is the most frequent genre in our dataset


# In[45]:


#                                      Q2 WHAT GENRES HAS HIGHEST VOTES?

# visualizing vote_average column
sns.catplot(y='Vote_Average', data=df, kind='count',
            order=df['Vote_Average'].value_counts().index,
            color='#4287f5')
plt.title('votes destribution')
plt.show()


# In[46]:


#                 Q3 WHAT MOVIE HAS GOT THE HIGHEST POPULARITY? WHAT IT'S GENRE?
# checking max popularity in dataset
df[df['Popularity'] == df['Popularity'].max()]


# In[ ]:


# spider-man: No way home has the highest popularity rate in our dataset it has genres of action, adventure, and sci-fi.


# In[47]:


#                Q4 WHAT MOVIE GOT THE LOWEST POPULARITY? AND WHAT IT'S GENRE?
# checking max popularity in dataset
df[df['Popularity'] == df['Popularity'].min()]


# In[ ]:


# the united states vs billie holiday(genre: music, drama, history) and Threads(genre: war, drama, sci-fi) are the lowest popularity films 


# In[48]:


#                Q5 WHICH YEAR HAS THE MOST FILMMED MOVIES?
df['Release_Date'].hist()
plt.title('Release_Date column distribution')
plt.show()


# In[ ]:


# after analyzing the above data we can see that year 2020 has the highest filmming rate 

