# Class contents and practices in google colab

# !pip install pandas

import os
import pandas as pd

# Create the output directory immediately so it always exists
os.makedirs('/content/output', exist_ok=True)

# Extract the file ID and construct the direct download URL
file_id = '1a-cUiboetphAFjMskjXZcf6ojrbPu9EM'
url = f'https://drive.google.com/uc?export=download&id={file_id}'

# Load the dataset
df = pd.read_csv(url)
display(df.head(10))

# test all the functions one by one (press:  Control+Shift+Enter)
df.tail(22)
df.shape
df.columns
df.columns.to_list()
df.dtypes
df.dtypes.value_counts()
df.info()
df.describe()
df.describe(include='all')

# working on dataset, dataframe, statistical summary
# screen type data, object, NaN

# result dataframe, removed noisy data, cleaned data
# saving fresh data
df.to_csv('fresh_data.csv', index=False)
df.to_excel('fresh_data.xlsx', index=False)
df.to_json('fresh_data.json', orient='records')
# Note: df.to_sql requires establishing a database engine, which is not configured in this notebook snippet.
# df.to_sql('fresh_data', con=engine, index=False, if_exists='replace')
df.to_string()
df.to_markdown()

# Save to the created directory
df.to_html('/content/output/fresh_data.html', index=False)

# HW --> from the given book at page 68
# Next chapter 

# Row Operation and handling Missing Values
noisyDiamond = pd.read_csv("noisyDiamond_data.csv")
display(noisyDiamond.head(10))
noisyDiamond.tail(10)
noisyDiamond.shape
noisyDiamond.columns
noisyDiamond.columns.to_list()
noisyDiamond.dtypes
noisyDiamond.dtypes.value_counts()
noisyDiamond.info()
noisyDiamond.describe()
noisyDiamond.describe(include='all')

# filter out missing values
noisyDiamond.iloc[2:20]
noisyDiamond[noisyDiamond['cut']]
# cut & fair
noisyDiamond[noisyDiamond['cut']=='fair']
rows_fair_or_good = noisyDiamond[noisyDiamond['cut'].isin(['fair', 'good'])]
noisyDiamond[noisyDiamond['price']>2000]

# another return capasity
noisyDiamond[noisyDiamond['cut']=='']

# next class will be on missing value handle and operations