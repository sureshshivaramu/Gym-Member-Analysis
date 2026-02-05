import pandas as pd

# Load dataset
df = pd.read_csv(r'D:\Gym-Member-Analysis\data\gym_members.csv')

# Drop missing values
df.dropna(inplace=True)

# Standardize categorical columns
df['Workout_Type'] = df['Workout_Type'].str.title()
df['Experience_Level'] = df['Experience_Level'].str.title()

# Save cleaned dataset
df.to_csv(r'D:\Gym-Member-Analysis\data\gym_members_cleaned.csv', index=False)
print("Data cleaning completed!")
