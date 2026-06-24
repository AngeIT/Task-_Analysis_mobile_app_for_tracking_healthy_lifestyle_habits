import pandas as pd 
from preprocessing import prepare_data

data = pd.read_csv('fit_trackr_data.csv')
df = prepare_data(data)



#1. What is the average duration of an activity?

avg_duration_by_activity = df.groupby('Activity')['Duration'].mean()
print(avg_duration_by_activity)

#2.What is the user's most common mood after an activity?

print(df.columns)

user_most_common_mood = df.groupby('Username')['Mood'].agg(lambda x: x.mode()[0])
print(user_most_common_mood)

#3.How much does the number of calories consumed vary?

calories_variation = df['Calories'].std()
print(f"Calories variation: {calories_variation:.2f}")

#4.What is the age difference between the oldest and youngest user in the central 50% of the data?

Q1 = df['Age'].quantile(0.25)
Q3 = df['Age'].quantile(0.75)
IQR = Q3 - Q1

print(f"Q1 (25th percentile): {Q1}")
print(f"Q3 (75th percentile): {Q3}")
print(f"IQR (age difference): {IQR}")

