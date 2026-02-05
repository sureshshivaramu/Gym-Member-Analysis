import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load cleaned data
df = pd.read_csv(r'D:\Gym-Member-Analysis\data\gym_members_cleaned.csv')

# 1. Average calories burned by workout type
plt.figure(figsize=(8,5))
sns.barplot(x='Workout_Type', y='Calories_Burned', data=df)
plt.title('Average Calories Burned by Workout Type')
plt.savefig(r'D:\Gym-Member-Analysis\visuals\charts\calories_by_workout.png')
plt.show()

# 2. Attendance distribution by experience level
plt.figure(figsize=(8,5))
sns.boxplot(x='Experience_Level', y='Attendance', data=df)
plt.title('Attendance Distribution by Experience Level')
plt.savefig(r'D:\Gym-Member-Analysis\visuals\charts\attendance_by_experience.png')
plt.show()

# 3. Dropout counts by experience level
plt.figure(figsize=(8,5))
sns.countplot(x='Experience_Level', hue='Dropout_Flag', data=df)
plt.title('Dropout Count by Experience Level')
plt.savefig(r'D:\Gym-Member-Analysis\visuals\charts\dropout_by_experience.png')
plt.show()
