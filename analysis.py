import pandas as pd
import matplotlib.pyplot as plt

# Read the workout log
df = pd.read_csv("workouts.csv", names=["Date", "Exercise", "Sets", "Reps", "Weight"])
df['Date'] = pd.to_datetime(df['Date'])

# Weekly average weight per exercise
weekly = df.groupby([pd.Grouper(key='Date', freq='W'), 'Exercise'])['Weight'].mean().unstack()

# Plot the weekly progress
weekly.plot(kind='bar', figsize=(10,6))
plt.title("Weekly Average Weight per Exercise")
plt.ylabel("Weight (kg)")
plt.savefig("weekly_progress.png")
print("Plot saved as weekly_progress.png")

