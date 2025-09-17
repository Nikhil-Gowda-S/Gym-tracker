import csv
import argparse
from datetime import date

# Argument parser
parser = argparse.ArgumentParser(description="Gym Workout Tracker")
parser.add_argument("action", choices=["add", "view"], help="add or view workouts")
parser.add_argument("--exercise", help="Exercise name")
parser.add_argument("--sets", type=int, help="Number of sets")
parser.add_argument("--reps", type=int, help="Number of reps")
parser.add_argument("--weight", type=float, help="Weight in kg")
args = parser.parse_args()

file = "workouts.csv"

# Add workout
if args.action == "add":
    if not all([args.exercise, args.sets, args.reps, args.weight]):
        print("Please provide exercise, sets, reps, and weight.")
        exit()
    with open(file, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([date.today(), args.exercise, args.sets, args.reps, args.weight])
    print(f"Added workout: {args.exercise}, {args.sets}x{args.reps} @ {args.weight}kg")

# View workouts
elif args.action == "view":
    try:
        with open(file, "r") as f:
            reader = csv.reader(f)
            for row in reader:
                print(", ".join(row))
    except FileNotFoundError:
        print("No workouts logged yet.")
