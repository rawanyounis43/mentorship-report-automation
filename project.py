import json
from datetime import datetime


class ReportEngine:
    """Handles the transformation of raw activity data into localized reports."""

    def __init__(self):
        # Linguistic mapping for gender-specific verb endings
        self.linguistic_rules = {
            "feminine": {
                "suffix": "ת",
                "verbs": {"עשה": "עשתה", "ביצע": "ביצעה", "שיחק": "שיחקה"}
            },
            "masculine": {
                "suffix": "",
                "verbs": {"עשה": "עשה", "ביצע": "ביצע", "שיחק": "שיחק"}
            }
        }

    def format_description(self, text, gender):
        """Applies linguistic logic to the description text."""
        rules = self.linguistic_rules.get(gender, self.linguistic_rules["feminine"])
        # Example logic: replace base verbs with gender-correct versions
        for base, inflected in rules["verbs"].items():
            text = text.replace(base, inflected)
        return text


class ActivityManager:
    """Handles data storage and retrieval."""

    def __init__(self, storage_file="reports_db.json"):
        self.storage_file = storage_file
        self.activities = self._load_data()

    def _load_data(self):
        try:
            with open(self.storage_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            return []

    def add_entry(self, date, category, duration, description):
        entry = {
            "id": len(self.activities) + 1,
            "timestamp": str(datetime.now()),
            "activity_date": date,
            "category": category,
            "duration": duration,
            "description": description
        }
        self.activities.append(entry)
        self._save_data()

    def _save_data(self):
        with open(self.storage_file, 'w', encoding='utf-8') as f:
            json.dump(self.activities, f, ensure_ascii=False, indent=4)


# --- Implementation ---

if __name__ == "__main__":
    # 1. Initialize systems
    db = ActivityManager()
    engine = ReportEngine()

    # 2. Add a new activity (simulating a 2-hour park visit)
    db.add_entry(
        date="2026-05-10",
        category="Outdoor Activity",
        duration=2,
        description="ביצע פעילות מחוץ לבית ושיחק בפארק."
    )

    # 3. Generate the "Perfect" Report
    print(f"{'=' * 10} AUTOMATED ACTIVITY REPORT {'=' * 10}")
    for act in db.activities:
        # Applying feminine form logic
        final_desc = engine.format_description(act['description'], gender="feminine")

        print(f"DATE: {act['activity_date']} | CATEGORY: {act['category']}")
        print(f"DURATION: {act['duration']} Hours")
        print(f"DETAILS: {final_desc}")
        print("-" * 40)