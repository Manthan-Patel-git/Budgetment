# AGENTS.md: AI Collaboration Documentation

## Overview of AI Usage
This project was developed in collaboration with Gemini. The AI acted as a technical consultant, software architect, and pair programmer throughout the development of Budgetment. The collaboration focused on translating financial budgeting principles into a functional Python command-line application.

## Areas of Contribution
- **Project Concept & Architecture:** The AI helped narrow down the structure to match my initial financial budgeting concept to a specific "Waterfall" cash-flow model. Most importantly it suggested the three-file structure (`main.py`, `storage.py`, `budget_logic.py`) to maintain a clean separation of concerns.
- **Logic Development:** The AI provided the core mathematical formulas for calculating "Safe-to-Spend" balances and the "Investable Surplus," ensuring my vision for "paying yourself last" (residual savings) was mathematically sound.
- **Error Handling & Debugging:** During development, the AI assisted in troubleshooting Python errors and managing "stale data" issues when the JSON schema was updated (e.g., renaming `investments_made` to `savings_investments`).
- **Testing & CI/CD:** The AI generated the initial `pytest` to help create the tests.

- **README.md:** The AI also assisted in helping write some of the README file's details to make sure I included all the important details.   

## Challenges and Lessons Learned
- **Schema Management:** One significant challenge was changing the data structure mid-development. Gemini explained that updating code does not automatically update existing local JSON files, requiring a manual reset or deletion of `budget_data.json` to avoid key errors.

- **Coding Errors:** Wrong commands and indentation errors in the `main.py` file initially caused the `report` command to fail. Through AI troubleshooting, I learned Python's commands better and to identify how Python's structural and whitespace affects `if/elif` blocks.


## Disclosure
All core financial logic, category definitions, and the "Waterfall" reporting structure were directed by myself, with the AI providing the implementation syntax and structural best practices. I manually tested and verified the code to ensure it met the specified requirements.