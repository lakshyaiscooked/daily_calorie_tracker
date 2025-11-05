# Daily Calorie Tracker
# Semester 1 Project
# Author: Lakshya Sisodia

print("=== Daily Calorie Tracker ===\n")

# Collect meal data
meal_names = []
calories = []

num_meals = int(input("How many meals did you have today? "))

i = 0
while i < num_meals:
    name = input("Enter meal name #" + str(i+1) + ": ")
    cal = int(input("Enter calories for " + name + ": "))
    meal_names.append(name)
    calories.append(cal)
    i = i + 1

# Calculate totals and average
total_calories = sum(calories)

if num_meals > 0:
    average_calories = total_calories / num_meals
else:
    average_calories = 0

# Ask daily limit
daily_limit = int(input("Enter your daily calorie limit: "))

# Show results neatly
print("\n--- Daily Summary ---")
print("Meal Name\tCalories")
print("-----------------------------")

i = 0
while i < num_meals:
    print(meal_names[i] + "\t\t" + str(calories[i]))
    i = i + 1

print("\nTotal:\t\t" + str(total_calories))
print("Average:\t" + str(average_calories))
print("Daily Limit:\t" + str(daily_limit))

if total_calories > daily_limit:
    print("WARNING: You have exceeded your daily limit!")
else:
    print("Within limit: Good job.")