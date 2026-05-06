<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Document</title>
</head>
<body>
    

import random

# Step 1: Get team names
home_team = input("Enter Home Team: ")
away_team = input("Enter Away Team: ")

# Step 2: Probabilities based on online-style statistics
# (These can be adjusted)
results = ["HW", "D", "AW"]
probabilities = [outcome]

# Step 3: Counters
home_win = 0
draw = 0
away_win = 0

# Step 4: Run 1555 pseudo-random simulations
for _ in range(1555):
    outcome = random.choices(results, probabilities)[0]
    
    if outcome == "HW":
        home_win += 1
    elif outcome == "D":
        draw += 1
    else:
        away_win += 1

# Step 5: Display results
print("\nMATCH ANALYSIS RESULTS")
print(f"{home_team} vs {away_team}")
print("----------------------")
print(f"HW is {home_win}")
print(f"D is {draw}")
print(f"AW is {away_win}")


</body>
</html>