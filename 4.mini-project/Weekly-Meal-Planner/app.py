
import os
import json
import re
import html
from pathlib import Path
from itertools import product

import pandas as pd
import streamlit as st
from groq import Groq
from dotenv import load_dotenv


# =====================================================
# 1. PAGE SETTINGS
# =====================================================

st.set_page_config(
    page_title="Weekly Meal Planner & Grocery List",
    page_icon="🍽️",
    layout="wide"
)


# =====================================================
# 2. DESIGN AND COLOUR SETTINGS
# =====================================================

st.markdown("""
<style>

.stApp {
    background-color: #F7F5EF !important;
    color: #24352D !important;
}

.block-container {
    max-width: 1250px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

h1 {
    color: #183D2B !important;
    font-weight: 850 !important;
}

h2, h3, h4 {
    color: #183D2B !important;
}

.stApp p,
.stApp label,
.stApp li {
    color: #24352D !important;
}

div[data-testid="stCaptionContainer"] p {
    color: #52665A !important;
    font-weight: 600 !important;
}

.dashboard-note {
    background-color: #E5EEE5;
    border-left: 5px solid #52775C;
    padding: 17px;
    border-radius: 12px;
    margin: 15px 0;
    color: #24352D !important;
}

div[data-testid="stWidgetLabel"] p {
    color: #24352D !important;
    font-weight: 650 !important;
}

div[data-baseweb="select"] > div {
    background-color: #2B2926 !important;
    border: 1px solid #77736C !important;
    border-radius: 10px !important;
}

div[data-baseweb="select"] *,
div[data-baseweb="select"] span {
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
}

div[data-baseweb="popover"],
div[data-baseweb="popover"] ul,
div[data-baseweb="menu"],
ul[role="listbox"] {
    background-color: #FFFFFF !important;
}

div[data-baseweb="popover"] *,
div[data-baseweb="menu"] *,
ul[role="listbox"] *,
li[role="option"] * {
    color: #24352D !important;
    -webkit-text-fill-color: #24352D !important;
    opacity: 1 !important;
}

li[role="option"]:hover {
    background-color: #E5EEE5 !important;
}

div[data-testid="stNumberInput"] {
    background: transparent !important;
    border: none !important;
    padding: 0 !important;
}

div[data-testid="stNumberInput"] input {
    background-color: #2B2926 !important;
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
    border: 1px solid #77736C !important;
    border-radius: 10px !important;
    font-weight: 600 !important;
}

div[data-testid="stNumberInput"] button {
    background-color: #2B2926 !important;
    color: #FFFFFF !important;
    border: 1px solid #77736C !important;
}

div[data-testid="stNumberInput"] button svg {
    fill: #FFFFFF !important;
    stroke: #FFFFFF !important;
}

div[data-testid="stFileUploader"] {
    background-color: #FFFFFF !important;
    border: 2px solid #B8CDBB !important;
    border-radius: 12px !important;
    padding: 16px !important;
}

div[data-testid="stFileUploader"] [data-testid="stFileUploaderDropzone"] {
    background-color: #FFFFFF !important;
    border: 2px dashed #78947D !important;
    border-radius: 10px !important;
}

div[data-testid="stFileUploader"] p,
div[data-testid="stFileUploader"] span,
div[data-testid="stFileUploader"] small,
div[data-testid="stFileUploader"] label {
    color: #24352D !important;
    -webkit-text-fill-color: #24352D !important;
    opacity: 1 !important;
}

div[data-testid="stFileUploader"] button {
    background-color: #52775C !important;
    color: #FFFFFF !important;
    border: none !important;
}

div[data-testid="stFileUploader"] button span {
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
}

div[data-testid="stAlert"] {
    background-color: #E5EEE5 !important;
    border: 1px solid #A9C4AD !important;
    border-left: 5px solid #52775C !important;
    border-radius: 12px !important;
}

div[data-testid="stAlert"] p,
div[data-testid="stAlert"] span,
div[data-testid="stAlert"] div {
    color: #183D2B !important;
    -webkit-text-fill-color: #183D2B !important;
    opacity: 1 !important;
}

div[data-testid="stAlert"] svg {
    fill: #52775C !important;
    color: #52775C !important;
}

.stButton > button,
.stDownloadButton > button {
    background-color: #A95732 !important;
    color: #FFFFFF !important;
    border: none !important;
    border-radius: 10px !important;
    font-weight: 750 !important;
}

.stButton > button *,
.stDownloadButton > button * {
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
}

.meal-card {
    background-color: #FFFFFF;
    border: 1px solid #D2DED3;
    border-radius: 15px;
    padding: 20px;
    min-height: 150px;
    margin-bottom: 12px;
    box-shadow: 0 4px 12px rgba(36,53,45,0.07);
}

.meal-card h4 {
    color: #416B4D !important;
}

.meal-card h3 {
    color: #183D2B !important;
}

.meal-card p {
    color: #405348 !important;
}

div[data-testid="stDataFrame"],
div[data-testid="stTable"] {
    background-color: #FFFFFF !important;
    border: 1px solid #D2DED3 !important;
    border-radius: 10px !important;
}

div[data-testid="stExpander"] {
    background-color: #FFFFFF !important;
    border: 1px solid #D2DED3 !important;
    border-radius: 10px !important;
}

div[data-testid="stExpander"] summary,
div[data-testid="stExpander"] summary * {
    color: #24352D !important;
}

div[data-testid="stMetric"] {
    background-color: #FFFFFF !important;
    border: 1px solid #D2DED3 !important;
    border-radius: 12px !important;
    padding: 14px !important;
}

div[data-testid="stMetric"] label,
div[data-testid="stMetricValue"],
div[data-testid="stMetricValue"] * {
    color: #183D2B !important;
    -webkit-text-fill-color: #183D2B !important;
}

hr {
    border-color: #D2DED3 !important;
}

.custom-success-message {
    display: block !important;
    background-color: #DCEBDD !important;
    color: #183D2B !important;
    border: 2px solid #78947D !important;
    border-left: 7px solid #52775C !important;
    border-radius: 12px !important;
    padding: 14px 18px !important;
    margin: 12px 0 18px 0 !important;
    font-size: 16px !important;
    font-weight: 750 !important;
    line-height: 1.5 !important;
    opacity: 1 !important;
}

.preparation-tip-box {
    display: block !important;
    background-color: #FFF0D9 !important;
    color: #593817 !important;
    border: 1px solid #E4B96F !important;
    border-left: 6px solid #C88932 !important;
    border-radius: 12px !important;
    padding: 14px 18px !important;
    margin: 12px 0 18px 0 !important;
    font-size: 15px !important;
    font-weight: 600 !important;
    line-height: 1.6 !important;
    opacity: 1 !important;
}

.custom-success-message *,
.preparation-tip-box * {
    color: inherit !important;
    -webkit-text-fill-color: currentColor !important;
    opacity: 1 !important;
}

</style>
""", unsafe_allow_html=True)


# =====================================================
# 3. HEADING
# =====================================================

st.title("🍽️ Weekly Meal Planner & Grocery List")
st.caption("Plan Better. Shop Smarter.")
st.caption("Educational project only · Not medical diet advice")


# =====================================================
# 4. LOAD API KEY
# =====================================================

load_dotenv()

API_KEY = os.getenv("GROQ_API_KEY")

if not API_KEY:
    try:
        API_KEY = st.secrets["GROQ_API_KEY"]
    except Exception:
        API_KEY = None


# =====================================================
# 5. LOAD RECIPE DATASET
# =====================================================

CSV_PATH = Path("data/recipes.csv")

if not CSV_PATH.exists():
    CSV_PATH = Path("recipes.csv")

uploaded_csv = st.file_uploader(
    "Upload Recipe CSV (Optional)",
    type=["csv"]
)

try:
    if uploaded_csv is not None:
        recipes = pd.read_csv(uploaded_csv)
    elif CSV_PATH.exists():
        recipes = pd.read_csv(CSV_PATH)
    else:
        st.error("recipes.csv file not found.")
        st.stop()

except Exception as error:
    st.error(f"Unable to load CSV: {error}")
    st.stop()


# =====================================================
# 6. VALIDATE DATASET
# =====================================================

required_columns = [
    "recipe_id",
    "recipe_name",
    "meal_type",
    "diet",
    "calories",
    "ingredients",
    "prep_minutes",
    "cuisine"
]

missing_columns = [
    column for column in required_columns
    if column not in recipes.columns
]

if missing_columns:
    st.error(f"Missing CSV columns: {missing_columns}")
    st.stop()

if recipes.empty:
    st.error("The uploaded recipe dataset is empty.")
    st.stop()


# =====================================================
# 7. CLEAN DATASET
# =====================================================

recipes["recipe_id"] = recipes["recipe_id"].astype(str).str.strip()
recipes["recipe_name"] = recipes["recipe_name"].astype(str).str.strip()

recipes["diet"] = (
    recipes["diet"].fillna("").astype(str).str.strip().str.lower()
)

recipes["meal_type"] = (
    recipes["meal_type"].fillna("").astype(str).str.strip().str.lower()
)

recipes["cuisine"] = (
    recipes["cuisine"].fillna("any").astype(str).str.strip().str.lower()
)

recipes["ingredients"] = (
    recipes["ingredients"].fillna("").astype(str)
)

recipes["calories"] = pd.to_numeric(
    recipes["calories"], errors="coerce"
)

recipes["prep_minutes"] = pd.to_numeric(
    recipes["prep_minutes"], errors="coerce"
)

recipes["diet"] = recipes["diet"].replace({
    "vegetarian": "veg",
    "non veg": "non-veg",
    "nonvegetarian": "non-veg",
    "non-vegetarian": "non-veg"
})

recipes = recipes.dropna(
    subset=["recipe_id", "recipe_name", "calories", "prep_minutes"]
).copy()

recipes = recipes[
    (recipes["recipe_id"] != "") &
    (recipes["recipe_name"] != "") &
    (recipes["meal_type"].isin(["breakfast", "lunch", "dinner"])) &
    (recipes["diet"].isin(["veg", "non-veg", "vegan"]))
].copy()

recipes = recipes.drop_duplicates(
    subset=["recipe_id"]
).reset_index(drop=True)

if recipes.empty:
    st.error("No valid recipes were found in the dataset.")
    st.stop()


# =====================================================
# 8. VIEW DATASET
# =====================================================

with st.expander("📂 View Recipe Dataset"):
    total_recipes = recipes["recipe_id"].count()
    st.write(f"Total recipes: {total_recipes}")

    st.dataframe(
        recipes,
        use_container_width=True,
        hide_index=True
    )


# =====================================================
# 9. USER PREFERENCES
# =====================================================

st.markdown(
    '<p style="color:#183D2B;font-size:25px;font-weight:800;">✨ Customize Your Meal Plan</p>',
    unsafe_allow_html=True
)

st.markdown("""
<div class="dashboard-note">
Choose your food preferences and let AI organize your weekly meals.
</div>
""", unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)

with col1:
    diet = st.selectbox(
        "🥗 Diet Type",
        ["Veg", "Non-veg", "Vegan"]
    )

with col2:
    calorie_limit = st.number_input(
        "🔥 Daily Calorie Limit",
        min_value=500,
        max_value=5000,
        value=1800,
        step=100
    )

with col3:
    cuisine_options = ["Any"] + sorted(
        recipes["cuisine"].dropna().unique().tolist()
    )

    cuisine = st.selectbox(
        "🌎 Preferred Cuisine",
        cuisine_options,
        format_func=lambda value: value.title()
        if value != "Any" else value
    )


# =====================================================
# 10. FILTER RECIPES - CORRECTED
# =====================================================

diet_recipes = recipes[
    recipes["diet"] == diet.lower()
].copy()

if diet_recipes.empty:
    st.error(f"No recipes available for {diet}.")
    st.stop()

if cuisine == "Any":
    filtered_recipes = diet_recipes.copy()

else:
    selected_cuisine = diet_recipes[
        diet_recipes["cuisine"] == cuisine.lower()
    ].copy()

    recipe_groups = []
    fallback_meals = []

    for meal in ["breakfast", "lunch", "dinner"]:

        meal_recipes = selected_cuisine[
            selected_cuisine["meal_type"] == meal
        ]

        # At least two recipes are needed for consecutive-day variety
        if meal_recipes["recipe_id"].nunique() < 2:

            other_recipes = diet_recipes[
                (diet_recipes["meal_type"] == meal) &
                (diet_recipes["cuisine"] != cuisine.lower())
            ]

            meal_recipes = pd.concat(
                [meal_recipes, other_recipes],
                ignore_index=True
            ).drop_duplicates(subset=["recipe_id"])

            fallback_meals.append(meal.title())

        recipe_groups.append(meal_recipes)

    filtered_recipes = pd.concat(
        recipe_groups,
        ignore_index=True
    ).drop_duplicates(subset=["recipe_id"])

    if fallback_meals:
        st.warning(
            "Additional recipes from other cuisines have been included "
            "for variety in: " + ", ".join(fallback_meals) + "."
        )


# =====================================================
# 11. CHECK AVAILABILITY - CORRECTED
# =====================================================

for meal in ["breakfast", "lunch", "dinner"]:

    count = filtered_recipes.loc[
        filtered_recipes["meal_type"] == meal,
        "recipe_id"
    ].nunique()

    if count < 2:
        st.error(
            f"At least 2 different {meal} recipes are required "
            "to generate a seven-day plan without consecutive-day repetition."
        )
        st.stop()

total_filtered_recipes = filtered_recipes["recipe_id"].nunique()

st.markdown(
    f'<div class="custom-success-message">✓ {total_filtered_recipes} recipes available for your selection.</div>',
    unsafe_allow_html=True
)


# =====================================================
# 12. RECIPE AVAILABILITY TABLE
# =====================================================

st.markdown(
    '<p style="color:#183D2B;font-size:25px;font-weight:800;">📊 Recipe Availability</p>',
    unsafe_allow_html=True
)

availability = (
    filtered_recipes.groupby("meal_type")
    .agg(
        Total_Recipes=("recipe_id", "count"),
        Minimum_Calories=("calories", "min"),
        Maximum_Calories=("calories", "max")
    )
    .reset_index()
)

st.dataframe(
    availability,
    use_container_width=True,
    hide_index=True
)


# =====================================================
# 13. GROCERY LIST FUNCTION
# =====================================================

def create_grocery_list(plan, recipe_table):

    selected_ids = []

    for day in plan:
        for meal in ["breakfast", "lunch", "dinner"]:
            selected_ids.append(str(day[meal]))

    recipe_lookup = {
        str(row["recipe_id"]): row
        for _, row in recipe_table.iterrows()
    }

    ingredient_rows = []

    for recipe_id in selected_ids:

        recipe = recipe_lookup.get(recipe_id)

        if recipe is None:
            continue

        ingredients = str(recipe["ingredients"]).split(";")

        for item in ingredients:

            parts = item.strip().split(":")

            if len(parts) != 3:
                continue

            name = parts[0].strip()
            quantity = parts[1].strip()
            unit = parts[2].strip()

            try:
                quantity = float(quantity)
            except ValueError:
                continue

            if name and unit:
                ingredient_rows.append({
                    "Ingredient": name.title(),
                    "Quantity": quantity,
                    "Unit": unit
                })

    if not ingredient_rows:
        return pd.DataFrame(
            columns=["Ingredient", "Quantity", "Unit"]
        )

    ingredient_df = pd.DataFrame(ingredient_rows)

    grocery_df = (
        ingredient_df.groupby(
            ["Ingredient", "Unit"],
            as_index=False
        )["Quantity"].sum()
    )

    grocery_df["Quantity"] = grocery_df["Quantity"].round(2)

    return grocery_df


# =====================================================
# 14. VALIDATE AI PLAN
# =====================================================

def validate_plan(plan_data, recipe_lookup, selected_diet, daily_limit):

    if not isinstance(plan_data, list) or len(plan_data) != 7:
        raise ValueError("AI must return exactly seven days.")

    validated_plan = []
    previous_day_ids = set()

    for day_index, day in enumerate(plan_data):

        if not isinstance(day, dict):
            raise ValueError("Each day must be a valid JSON object.")

        current_day = {
            "day": str(day.get("day", f"Day {day_index + 1}")),
            "prep_tip": str(
                day.get("prep_tip", "Prepare ingredients in advance.")
            )
        }

        meal_calorie_values = []
        current_day_ids = set()

        for meal in ["breakfast", "lunch", "dinner"]:

            recipe_id = str(day.get(meal, "")).strip()

            if recipe_id not in recipe_lookup:
                raise ValueError(f"Invalid recipe ID: {recipe_id}")

            if recipe_id in previous_day_ids:
                raise ValueError(
                    f"Recipe {recipe_id} was repeated from the previous day."
                )

            if recipe_id in current_day_ids:
                raise ValueError(
                    f"Recipe {recipe_id} was repeated within the same day."
                )

            current_day_ids.add(recipe_id)

            recipe = recipe_lookup[recipe_id]

            if recipe["meal_type"] != meal:
                raise ValueError(
                    f"Recipe {recipe_id} has an incorrect meal type."
                )

            if recipe["diet"] != selected_diet.lower():
                raise ValueError(
                    f"Recipe {recipe_id} does not match the selected diet."
                )

            if selected_diet.lower() == "vegan":

                ingredient_names = [
                    part.split(":")[0].strip().lower()
                    for part in str(recipe["ingredients"]).split(";")
                ]

                non_vegan_terms = [
                    "milk", "curd", "paneer", "cheese",
                    "butter", "ghee", "yogurt", "egg",
                    "chicken", "fish", "meat"
                ]

                if any(
                    term in ingredient_names
                    for term in non_vegan_terms
                ):
                    raise ValueError(
                        f"Recipe {recipe_id} may contain a non-vegan ingredient."
                    )

            current_day[meal] = recipe_id
            meal_calorie_values.append(float(recipe["calories"]))

        daily_calories = pd.Series(
            meal_calorie_values,
            dtype="float64"
        ).sum()

        if daily_calories > daily_limit:
            raise ValueError(
                f"{current_day['day']} exceeds the calorie limit."
            )

        current_day["total_calories"] = int(round(daily_calories))
        validated_plan.append(current_day)
        previous_day_ids = current_day_ids

    return validated_plan


# =====================================================
# 15. FALLBACK PLAN - BACKTRACKING CORRECTION
# =====================================================

def build_fallback_plan(recipe_table, daily_limit):

    breakfast = recipe_table[
        recipe_table["meal_type"] == "breakfast"
    ].to_dict(orient="records")

    lunch = recipe_table[
        recipe_table["meal_type"] == "lunch"
    ].to_dict(orient="records")

    dinner = recipe_table[
        recipe_table["meal_type"] == "dinner"
    ].to_dict(orient="records")

    valid_combinations = []

    for b, l, d in product(breakfast, lunch, dinner):

        total = pd.Series(
            [
                float(b["calories"]),
                float(l["calories"]),
                float(d["calories"])
            ],
            dtype="float64"
        ).sum()

        if total <= daily_limit:

            recipe_ids = (
                str(b["recipe_id"]),
                str(l["recipe_id"]),
                str(d["recipe_id"])
            )

            valid_combinations.append(
                (b, l, d, total, recipe_ids)
            )

    if not valid_combinations:

        minimum = pd.Series([
            pd.Series(
                [float(x["calories"]) for x in breakfast],
                dtype="float64"
            ).min(),

            pd.Series(
                [float(x["calories"]) for x in lunch],
                dtype="float64"
            ).min(),

            pd.Series(
                [float(x["calories"]) for x in dinner],
                dtype="float64"
            ).min()
        ]).sum()

        raise ValueError(
            f"No combination fits the {daily_limit} calorie limit. "
            f"The lowest available combination is "
            f"{int(minimum)} calories."
        )

    valid_combinations.sort(
        key=lambda item: item[3]
    )

    day_names = [
        "Monday", "Tuesday", "Wednesday",
        "Thursday", "Friday", "Saturday", "Sunday"
    ]

    failed_states = set()

    def find_week(day_index, previous_day_ids):

        if day_index == 7:
            return []

        state = (
            day_index,
            tuple(sorted(previous_day_ids))
        )

        if state in failed_states:
            return None

        for combination in valid_combinations:

            b, l, d, total, recipe_ids = combination

            current_day_ids = set(recipe_ids)

            if not current_day_ids.isdisjoint(previous_day_ids):
                continue

            remaining_days = find_week(
                day_index + 1,
                current_day_ids
            )

            if remaining_days is not None:

                current_day = {
                    "day": day_names[day_index],
                    "breakfast": recipe_ids[0],
                    "lunch": recipe_ids[1],
                    "dinner": recipe_ids[2],
                    "prep_tip": (
                        "Prepare ingredients in advance "
                        "to save time."
                    ),
                    "total_calories": int(round(total))
                }

                return [current_day] + remaining_days

        failed_states.add(state)

        return None

    plan = find_week(0, set())

    if plan is None:

        raise ValueError(
            "The available recipes cannot form a seven-day plan "
            "without repeating recipes on consecutive days. "
            "Please upload more recipes."
        )

    return plan


# =====================================================
# 16. EXTRACT JSON
# =====================================================

def extract_json(response_text):

    if not response_text:
        raise ValueError("AI returned an empty response.")

    response_text = response_text.strip()

    response_text = re.sub(
        r"^```(?:json)?\s*",
        "",
        response_text,
        flags=re.IGNORECASE
    )

    response_text = re.sub(
        r"\s*```$",
        "",
        response_text
    )

    start = response_text.find("{")
    end = response_text.rfind("}")

    if start == -1 or end == -1:
        raise ValueError("AI did not return valid JSON.")

    return json.loads(response_text[start:end + 1])


# =====================================================
# 17. GENERATE WEEKLY MEAL PLAN
# =====================================================

st.markdown("---")

if st.button(
    "✨ Generate My Weekly Meal Plan",
    type="primary",
    use_container_width=True
):

    recipe_columns = [
        "recipe_id", "recipe_name", "meal_type", "diet",
        "calories"
    ]

    recipe_data = filtered_recipes[
        recipe_columns
    ].to_dict(orient="records")

    recipe_lookup = {
        str(row["recipe_id"]): row
        for _, row in filtered_recipes.iterrows()
    }

    base_prompt = f"""
You are an AI Weekly Meal Planning Assistant.

USER PREFERENCES:
Diet: {diet}
Daily calorie limit: {calorie_limit}
Cuisine: {cuisine}

AVAILABLE RECIPES:
{json.dumps(recipe_data)}

RULES:
1. Generate exactly seven days.
2. Each day must contain breakfast, lunch and dinner.
3. Use only the recipe IDs in the dataset.
4. Match every recipe to its correct meal type.
5. Match every recipe to the selected diet.
6. Each day's total calories must be within the calorie limit.
7. Do not repeat any recipe on consecutive days.
8. Do not invent recipe IDs.
9. Add one short preparation tip per day.
10. Return valid JSON only, without Markdown code fences or explanations.
11. Before returning, verify that all 21 recipe IDs exist in the dataset.
12. Do not repeat a recipe within the same day or on consecutive days.
13. Ensure exactly seven day objects, each containing three meals and one preparation tip.
14. Return recipe IDs as numbers, not strings.

FORMAT:
{{
    "days": [
        {{
            "day": "Monday",
            "breakfast":1,
            "lunch": 10,
            "dinner": 41,
            "prep_tip": "Preparation tip"
        }}
    ]
}}

Return exactly seven day objects.
"""

    validated_plan = None
    last_error = None

    client = Groq(api_key=API_KEY) if API_KEY else None

    if client is not None:

        with st.spinner("AI is preparing your weekly meal plan..."):

            for attempt in range(5):

                retry_prompt = ""

                if last_error:
                    retry_prompt = f"""
The previous plan failed validation:
{last_error}

Please correct the plan and return valid JSON only.
"""

                try:

                    response = client.chat.completions.create(
                        model="openai/gpt-oss-120b",
                        messages=[
                            {
                                "role": "user",
                                "content": base_prompt + retry_prompt
                            }
                        ],
                        temperature=0.2,
                        max_tokens=4000
                    )

                    response_text = response.choices[0].message.content
                    ai_data = extract_json(response_text)

                    validated_plan = validate_plan(
                        ai_data.get("days"),
                        recipe_lookup,
                        diet,
                        calorie_limit
                    )

                    break

                except Exception as error:
                    last_error = str(error)

    if validated_plan is None:

        st.warning(
            "AI could not create a valid plan. Trying the available recipes."
        )

        try:
            validated_plan = build_fallback_plan(
                filtered_recipes,
                calorie_limit
            )

        except Exception as error:
            st.error(f"Unable to generate a plan: {error}")

            if last_error:
                st.caption(f"AI error: {last_error}")

            st.stop()

    st.markdown(
        '<div class="custom-success-message">✓ Your weekly meal plan has been generated successfully!</div>',
        unsafe_allow_html=True
    )

    # =================================================
    # 18. DISPLAY WEEKLY PLAN
    # =================================================

    st.markdown("---")
    st.markdown(
        '<p style="color:#183D2B;font-size:25px;font-weight:800;">📅 Your Weekly Meal Plan</p>',
        unsafe_allow_html=True
    )

    meal_icons = {
        "breakfast": "🌅",
        "lunch": "☀️",
        "dinner": "🌙"
    }

    for day in validated_plan:

        st.markdown(f"### 🌿 {day['day']}")

        columns = st.columns(3)

        for column, meal in zip(
            columns,
            ["breakfast", "lunch", "dinner"]
        ):

            recipe = recipe_lookup[day[meal]]

            with column:

                st.markdown(f"""
                <div class="meal-card">
                    <h4>{meal_icons[meal]} {meal.title()}</h4>
                    <h3>{recipe["recipe_name"]}</h3>
                    <p>🔥 {recipe["calories"]} calories</p>
                    <p>⏱️ {recipe["prep_minutes"]} minutes</p>
                </div>
                """, unsafe_allow_html=True)

        st.metric(
            f"Total Calories - {day['day']}",
            f"{day['total_calories']} kcal"
        )

        st.markdown(
            f'<div class="preparation-tip-box">💡 <strong>Preparation Tip:</strong> {html.escape(str(day["prep_tip"]))}</div>',
            unsafe_allow_html=True
        )

        st.divider()

    # =================================================
    # 19. GROCERY LIST
    # =================================================

    st.markdown(
        '<p style="color:#183D2B;font-size:25px;font-weight:800;">🛒 Weekly Grocery List</p>',
        unsafe_allow_html=True
    )

    grocery_df = create_grocery_list(
        validated_plan,
        filtered_recipes
    )

    if grocery_df.empty:

        st.warning("No valid ingredient quantities were found.")

    else:

        st.dataframe(
            grocery_df,
            use_container_width=True,
            hide_index=True
        )

        csv_data = grocery_df.to_csv(index=False).encode("utf-8")

        st.download_button(
            "⬇️ Download Grocery List CSV",
            data=csv_data,
            file_name="weekly_grocery_list.csv",
            mime="text/csv"
        )


# =====================================================
# 20. CUISINE SUMMARY
# =====================================================

st.markdown("---")

st.markdown(
    '<p style="color:#183D2B;font-size:25px;font-weight:800;">🌎 Recipe Availability by Cuisine</p>',
    unsafe_allow_html=True
)

cuisine_summary = (
    recipes.groupby(["diet", "cuisine", "meal_type"])
    .size()
    .reset_index(name="Recipe Count")
)

st.dataframe(
    cuisine_summary,
    use_container_width=True,
    hide_index=True
)


# =====================================================
# 21. DIET-WISE RECIPE SUMMARY
# =====================================================

st.markdown(
    '<p style="color:#183D2B;font-size:25px;font-weight:800;">🍽️ Available Recipes by Diet</p>',
    unsafe_allow_html=True
)

diet_icons = {
    "veg": "🥗",
    "non-veg": "🍗",
    "vegan": "🌱"
}

for diet_name in ["veg", "non-veg", "vegan"]:

    st.markdown(
        f"### {diet_icons[diet_name]} {diet_name.title()} Recipes"
    )

    diet_data = recipes[
        recipes["diet"] == diet_name
    ]

    summary = (
        diet_data.groupby("cuisine")
        .agg(
            Total_Recipes=("recipe_id", "count"),
            Breakfast=(
                "meal_type",
                lambda values: (values == "breakfast").sum()
            ),
            Lunch=(
                "meal_type",
                lambda values: (values == "lunch").sum()
            ),
            Dinner=(
                "meal_type",
                lambda values: (values == "dinner").sum()
            )
        )
        .reset_index()
    )

    if summary.empty:
        st.info(f"No {diet_name} recipes available.")
    else:
        st.dataframe(
            summary,
            use_container_width=True,
            hide_index=True
        )


# =====================================================
# 22. FOOTER
# =====================================================

st.markdown("---")

st.caption(
    "Weekly Meal Planner & Grocery List | "
    "Powered by AI, Python, Streamlit and Pandas"
)
