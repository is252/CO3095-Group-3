import json
import os
import math


BUDGET_FILE = "budgets.json"


class Budget:

    # US15 - Initialise budget storage
    def __init__(self):
        self.budgets = self.load_budgets()

    # US15 - Load existing budget records
    def load_budgets(self):
        if not os.path.exists(BUDGET_FILE):
            return []

        try:
            with open(BUDGET_FILE, "r", encoding="utf-8") as file:
                budgets = json.load(file)

            if not isinstance(budgets, list):
                raise ValueError("Invalid budget data.")

            return budgets

        except (json.JSONDecodeError, OSError):
            raise ValueError("Unable to load budget records.")

    # US15 - Save budget records
    def save_budgets(self):
        with open(BUDGET_FILE, "w", encoding="utf-8") as file:
            json.dump(self.budgets, file, indent=4)


    # US15 - Record or update a project budget
    def set_budget(self, project_id, amount):

        if type(project_id) is not int or project_id <= 0:
            raise ValueError("Invalid project ID.")

        if (
            isinstance(amount, bool)
            or not isinstance(amount, (int, float))
            or not math.isfinite(amount)
            or amount < 0
        ):
            raise ValueError("Budget must be a valid non-negative amount.")

        for budget in self.budgets:
            if budget["project_id"] == project_id:
                budget["allocated_budget"] = round(amount, 2)
                self.save_budgets()
                return budget

        new_budget = {
            "project_id": project_id,
            "allocated_budget": round(amount, 2),
            "expenditure": 0.00
        }

        self.budgets.append(new_budget)
        self.save_budgets()

        return new_budget


    # US15 - Record or update project expenditure
    def set_expenditure(self, project_id, amount):

        if type(project_id) is not int or project_id <= 0:
            raise ValueError("Invalid project ID.")

        if (
            isinstance(amount, bool)
            or not isinstance(amount, (int, float))
            or not math.isfinite(amount)
            or amount < 0
        ):
            raise ValueError(
                "Expenditure must be a valid non-negative amount."
            )

        for budget in self.budgets:
            if budget["project_id"] == project_id:
                budget["expenditure"] = round(amount, 2)
                self.save_budgets()
                return budget

        raise ValueError("Budget not found for this project.")


    # US15 - Calculate remaining project budget
    def get_remaining_budget(self, project_id):

        if type(project_id) is not int or project_id <= 0:
            raise ValueError("Invalid project ID.")

        for budget in self.budgets:
            if budget["project_id"] == project_id:
                remaining = (
                    budget["allocated_budget"] - budget["expenditure"]
                )
                return round(remaining, 2)

        raise ValueError("Budget not found for this project.")


    # US15 - Identify project budget overruns
    def is_over_budget(self, project_id):

        remaining = self.get_remaining_budget(project_id)

        return remaining < 0


    # US15 - Retrieve project budget information
    def get_budget(self, project_id):

        if type(project_id) is not int or project_id <= 0:
            raise ValueError("Invalid project ID.")

        for budget in self.budgets:
            if budget["project_id"] == project_id:
                return budget.copy()

        raise ValueError("Budget not found for this project.")

    