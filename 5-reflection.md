# Reflection

## What AI did well

-AI generated a structured 7-day meal plan with breakfast, lunch, and dinner.
-It selected recipes based on the user's diet preference, cuisine, and daily calorie limit.
-It helped provide meal preparation tips for the week.
-It generated responses in JSON format, making it easier for the application to process the meal plan.
-It helped reduce the time required for manual meal planning.


## Where AI failed

-Sometimes AI selected the same recipe on consecutive days.
-Occasionally, it generated invalid JSON or recipe IDs that did not match the dataset.
-Some generated plans did not satisfy the daily calorie limit or selected diet preference.
-AI could not always generate a valid plan when there were insufficient recipe combinations.
-It sometimes required multiple attempts to generate a valid weekly plan.


## What I will do differently

-I will improve the prompt by giving clearer instructions and stricter output requirements.
-I will validate recipe IDs, meal types, diet preferences, and calorie limits using Python.
-I will use Pandas to calculate daily calorie totals and combine grocery quantities accurately.
-I will maintain a larger recipe dataset to improve meal variety.
-I will test the application with different diet preferences, cuisines, and calorie limits to improve reliability.
