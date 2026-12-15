# Weekly Meal Planner & Grocery List

## 1. Project Overview

The Weekly Meal Planner & Grocery List is an AI-powered web application developed using Python and Streamlit. It helps users generate a 7-day meal plan based on their dietary preference, calorie limit and preferred cuisine.

The application also generates a combined grocery list from the selected recipes.

https://app-template-kit--44110464-meal.streamlit.app/
## 2. Problem Statement

Planning meals for an entire week can be time-consuming. Users need to consider their dietary preferences, calorie requirements, available recipes and grocery quantities.

This project aims to simplify weekly meal planning using Generative AI and Python.

## 3. Objectives

- Generate a weekly meal plan for 7 days.
- Support Veg, Vegan and Non-veg preferences.
- Allow users to select different cuisines.
- Consider the user's daily calorie limit.
- Generate a combined grocery list.
- Allow grocery lists to be downloaded as CSV files.

## 4. Technologies Used

- Python – Application development.
- Streamlit – Interactive web interface.
- Pandas – Data processing and calculations.
- Groq API – Generative AI integration.
- CSV – Recipe dataset storage.
- VS Code – Development environment.

## 5. Dataset Description

The application uses a custom sample dataset prepared for this project, containing 100 recipes.

The dataset is stored in `data/recipes.csv`.

The dataset includes:
- Recipe ID
- Recipe Name
- Meal Type
- Diet
- Calories
- Ingredients
- Preparation Time
- Cuisine

Ingredients are stored in the format `ingredient:quantity:unit`.

## 6. Key Features

1. User-friendly Streamlit interface.
2. CSV upload and recipe preview.
3. Diet and cuisine selection.
4. Calorie limit input.
5. AI-generated 7-day meal plans.
6. Breakfast, Lunch and Dinner for each day.
7. Daily calorie calculation.
8. Combined grocery list generation.
9. Grocery list CSV download.
10. Input validation and error handling.

## 7. AI Workflow

1. The user selects diet, calorie limit and cuisine.
2. The application filters available recipes using Pandas.
3. Necessary recipe information is sent to the Groq API.
4. The AI generates a weekly meal plan in JSON format.
5. The application validates the generated plan.
6. Invalid plans are sent for regeneration.
7. A fallback mechanism attempts to build a plan using available recipes.
8. Pandas processes the ingredients and combines grocery quantities.
9. The final meal plan and grocery list are displayed.

### AI Model Used

- Provider: Groq API
- Model: `openai/gpt-oss-120b`
- Output format: JSON

### Prompt Management

The prompt instructions are documented in `prompts/meal_plan_prompt.txt`. The active prompt used by the application is maintained in `app.py`.

The prompt instructs the AI to:
- Generate exactly 7 days of meals.
- Select recipes using valid recipe IDs.
- Match the selected diet and meal type.
- Follow the daily calorie limit.
- Avoid consecutive-day recipe repetition.
- Return valid JSON output.

## 8. Data Processing Using Pandas

Pandas is used for:
- Reading the recipe CSV file.
- Filtering recipes by diet and cuisine.
- Grouping ingredients.
- Combining ingredient quantities.
- Calculating daily calorie totals.
- Preparing the grocery list.

## 9. Testing and Improvement

The application was tested with 15 functional test cases.

Tests included:
- Veg meal plan generation.
- Vegan meal plan generation.
- Non-veg meal plan generation.
- Different cuisine selections.
- Any cuisine selection.
- Grocery list generation and CSV download.
- Low calorie limit validation.
- Successful generation with a higher calorie limit.
- Missing ingredient handling.
- Consecutive-day repetition validation.
- Different diet and cuisine combinations.
- Improved prompt and successful retesting.

### Test Results

- Total functional tests: 15
- Passed: 15
- Failed: 0

Refer to `tests/test-log.md` for the detailed testing record.

### Prompt Improvement

The AI prompt was improved by adding stricter JSON output requirements, recipe ID verification, meal type and diet matching, and consecutive-day repetition rules.

The application was tested again after the prompt modification, and the retest successfully generated a valid weekly meal plan.

## 10. Responsible AI

- Generated meal plans are checked against available recipe information.
- Dietary preferences are validated.
- Vegan plans are checked to ensure they do not contain dairy ingredients.
- Daily calorie limits are checked during plan validation.
- Missing or invalid information is handled through error checking.
- No real personal or confidential data should be uploaded.
- The application is intended for general meal planning and is not a substitute for professional nutritional advice.

## 11. How to Run the Application Locally

1. Install the required packages:

   `pip install -r requirements.txt`

2. Configure the Groq API key in the `.env` file.

3. Run the Streamlit application:

   `streamlit run app.py`

4. Open the local URL displayed in the terminal.

For deployment, the Groq API key is configured securely through Streamlit Community Cloud Secrets.

## 12. Live Application

The application is deployed using Streamlit Community Cloud.

Live App Link:

https://app-template-kit--44110464-dhumx5awvcdnedqjatfzny.streamlit.app/

## 13. Future Enhancements

- Add more recipes to the dataset.
- Improve nutritional information accuracy.
- Add user profiles and saved meal plans.
- Include recipe images and preparation instructions.
- Improve grocery list organization.

## 14. Conclusion

The Weekly Meal Planner & Grocery List demonstrates how Generative AI, Python, Pandas and Streamlit can be combined to simplify weekly meal planning and grocery preparation.
