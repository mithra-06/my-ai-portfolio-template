# Weekly Meal Planner – Testing Log

| Test No. | Test Case | Expected Result | Actual Result | Status |
|---|---|---|---|---|
| 1 | Generate Veg meal plan | 7-day meal plan | Generated successfully | PASS |
| 2 | Generate Vegan meal plan | Vegan meal plan | Generated successfully | PASS |
| 3 | Generate Non-veg meal plan | Non-veg meal plan | Generated successfully | PASS |
| 4 | Select South Indian cuisine | South Indian meal plan | Generated successfully | PASS |
| 5 | Select Chinese cuisine | Chinese meal plan | Generated successfully | PASS |
| 6 | Select Any cuisine | Meal plan from available cuisines | Generated successfully | PASS |
| 7 | Download grocery list | CSV file should download | Downloaded successfully | PASS |
| 8 | Set calorie limit to 500 | Display validation error if no valid combination exists | Correct error displayed | PASS |
| 9 | Set calorie limit to 1500 | Generate valid meal plan | Generated successfully | PASS |
| 10 | Upload CSV with missing ingredients | Handle empty ingredients without crashing | Plan and grocery list generated | PASS |
| 11 | Check consecutive-day recipe repetition | No recipe should repeat on consecutive days | No consecutive-day repeats found | PASS |
## Additional Tests
| 12 | Veg + South Indian | Generate a valid 7-day meal plan | Generated successfully | PASS |
| 13 | Vegan + Chinese | Generate a valid 7-day meal plan | Generated successfully | PASS |
| 14 | Non-veg + Any cuisine | Generate a valid 7-day meal plan | Generated successfully | PASS |
| 15 | Improved prompt and retesting | Generate a valid 7-day meal plan | Generated successfully | PASS |

## Additional Observation

- Improved the AI prompt with stricter JSON output requirements.
- Added checks for valid recipe IDs, meal types, diet preferences and consecutive-day repetition.
- Updated the JSON format to use numeric recipe IDs.
- Retested the application successfully after the prompt improvement.

## Conclusion

The application successfully passed all 15 functional tests. Weekly meal generation, diet and cuisine selection, calorie validation, recipe variety, grocery list generation, CSV download and improved prompt validation worked as expected.

## Observations
- Diet and cuisine selection worked successfully.
- Weekly meal plans were generated.
- Grocery list generation and CSV download worked.
- Low calorie limit validation displayed an appropriate error.
- Missing ingredient information did not crash the application.
- Improved the AI prompt with stricter JSON output requirements.
- Added checks for valid recipe IDs, meal types, diet preferences and consecutive-day repetition.
- Updated the JSON format to use numeric recipe IDs.
- Retested the application successfully after the prompt improvement.

## Conclusion
The application successfully passed all 14 functional tests. Diet and cuisine selection, weekly meal generation, calorie validation, consecutive-day recipe repetition checks, grocery list generation, and CSV download worked as expected.