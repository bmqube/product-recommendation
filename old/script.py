import pandas as pd

# Read the CSV file
df = pd.read_csv('merged_file.csv')

# Reorder the columns
cols = df.columns.tolist()
cols = cols[:1] + cols[-3:] + cols[1:-3]
df = df[cols]

# Save the DataFrame to a new CSV file
df.to_csv('reordered_file.csv', index=False)