# AI Weekly Meal Planner & Grocery List – Slide Outline

## Slide 1: Title
- Mini Project: AI-32
- Project Name: AI Weekly Meal Planner & Grocery List
- A smart application that creates a 7-day meal plan and combines ingredients into a weekly grocery list.
- Technologies: Python, Streamlit, Groq API and Pandas.

## Slide 2: Problem Statement
- Planning meals for an entire week takes time.
- Users need to consider meal variety, diet preferences, cuisine and calories.
- Preparing separate shopping lists can result in repeated ingredients and missed items.
- Project Goal: Build an AI-assisted application that generates a weekly meal plan and a combined grocery list.

## Slide 3: Objectives and Key Features
- Personalized meal plans based on diet, cuisine and daily calorie limits.
- Seven-day schedule with breakfast, lunch and dinner.
- Recipe selection from an uploaded CSV dataset.
- Validation of recipe IDs, meal types, diet and calorie limits.
- Grocery ingredient quantity aggregation.
- Downloadable grocery list in CSV format.

## Slide 4: Technology Stack
- Python – Core application logic and data processing.
- Streamlit – Interactive web application and user interface.
- Groq API – AI-powered recipe selection and meal-plan generation.
- Pandas – Dataset filtering, calorie calculations and grocery aggregation.
- CSV – Recipe storage and grocery output.
- python-dotenv – API key configuration.

## Slide 5: System Workflow
1. Upload the recipe CSV dataset.
2. Validate the dataset and clean records.
3. Select diet, cuisine and calorie preferences.
4. Generate a seven-day meal plan using Groq API.
5. Validate the AI-generated output using Python.
6. Combine grocery ingredient quantities using Pandas.
7. Display the meal plan and download the grocery CSV.

**Important:** AI suggests the meal plan; Python performs validation and calculations.

## Slide 6: Dataset and Validation
- Uses a sample CSV dataset containing 100 recipes.
- Dataset fields include recipe ID, recipe name, meal type, diet, calories, ingredients, preparation time and cuisine.
- Checks required columns and valid records.
- Verifies recipe IDs, meal types and diet preferences.
- Checks daily calorie limits.
- Prevents consecutive-day recipe repetition.
- Pandas calculates calorie totals and groups grocery ingredients by name and unit.

## Slide 7: Testing and Results
- Recorded 15 test cases in the project test log.
- Tested different diets and cuisines.
- Checked calorie limits and missing ingredients.
- Tested consecutive-day repetition.
- Tested grocery CSV download.
- Improved prompts to request stricter JSON and valid recipe IDs.
- Reported test result: 15 passed, 0 failed.
- Checked deployment and application functionality.

## Slide 8: Reflection and Responsible AI
- AI generated structured weekly meal plans and followed user preferences.
- AI sometimes repeated recipes or returned invalid JSON and recipe IDs.
- Improvements include clearer prompts, stronger validation, more recipes and broader testing.
- The application is for meal-planning assistance, not medical or nutritional advice.
- Users should review generated plans and ingredient information.

## Slide 9: Conclusion
- The project makes weekly meal planning simpler and more organized.
- Combines AI-generated meal suggestions with Python validation.
- Uses Pandas for grocery calculations and ingredient aggregation.
- Demonstrates practical AI integration and application development.

**Thank You**
