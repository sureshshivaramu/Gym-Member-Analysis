import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report

# Load cleaned data
df = pd.read_csv(r'D:\Gym-Member-Analysis\data\gym_members_cleaned.csv')

# Encode categorical variables
df_encoded = pd.get_dummies(df[['Age', 'Experience_Level', 'Workout_Type', 'Attendance']], drop_first=True)

# Target variable
y = df['Dropout_Flag']

# Train/test split
X_train, X_test, y_train, y_test = train_test_split(df_encoded, y, test_size=0.2, random_state=42)

# Train Random Forest model
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# Predict on test set
y_pred = model.predict(X_test)

# Evaluate
print("Accuracy:", accuracy_score(y_test, y_pred))
print("\nClassification Report:\n", classification_report(y_test, y_pred))
