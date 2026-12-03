"""
Smart Gym Workout & Diet Planner (Milestone 2 Complete System)
Course: Computational Thinking and Programming (2026CSAE100)
Institution: Bennett University
"""

import csv
import os
from datetime import datetime

try:
    import matplotlib.pyplot as plt
    MATPLOTLIB_AVAILABLE = True
except ImportError:
    MATPLOTLIB_AVAILABLE = False

CSV_FILE = "permanent.csv"
REPORTS_DIR = "fitness_reports"


# ==============================================================================
# MODULE 5: Metric Input Validator (Lead: Arnav Maheshwari)
# ==============================================================================
def get_valid_string(prompt, allow_empty=False):
    while True:
        val = input(prompt).strip()
        if not val and not allow_empty:
            print(" [Error] Input cannot be empty. Please try again.")
            continue
        return val


def get_valid_gender():
    while True:
        gender = input("Enter Gender (Male/Female): ").strip().lower()
        if gender in ("male", "m"):
            return "Male"
        elif gender in ("female", "f"):
            return "Female"
        print(" [Error] Invalid gender. Please enter 'Male' or 'Female'.")


def get_valid_int(prompt, min_val, max_val):
    while True:
        raw = input(prompt).strip()
        try:
            val = int(raw)
            if min_val <= val <= max_val:
                return val
            print(f" [Error] Value must be between {min_val} and {max_val}.")
        except ValueError:
            print(" [Error] Invalid input. Please enter a whole number.")


def get_valid_float(prompt, min_val, max_val):
    while True:
        raw = input(prompt).strip()
        try:
            val = float(raw)
            if min_val <= val <= max_val:
                return val
            print(f" [Error] Value must be between {min_val} and {max_val}.")
        except ValueError:
            print(" [Error] Invalid input. Please enter a numeric value.")


# ==============================================================================
# MODULE 1: Caloric Profile Calculator (Lead: Prasukk Jain)
# ==============================================================================
def calculate_bmr(gender, weight_kg, height_cm, age):
    """Computes Basal Metabolic Rate using the Mifflin-St Jeor Equation."""
    base = (10 * weight_kg) + (6.25 * height_cm) - (5 * age)
    if gender == "Male":
        return round(base + 5, 2)
    return round(base - 161, 2)


def get_activity_multiplier(gym_days):
    """Determines activity multiplier based on weekly training frequency."""
    if gym_days <= 2:
        return 1.2
    elif gym_days <= 4:
        return 1.375
    elif gym_days <= 6:
        return 1.55
    return 1.725


def calculate_tdee(bmr, gym_days):
    """Calculates Total Daily Energy Expenditure."""
    multiplier = get_activity_multiplier(gym_days)
    return round(bmr * multiplier, 2)


# ==============================================================================
# MODULE 4: Workout Goal Customizer (Lead: Jayaditya Khatana)
# ==============================================================================
def customize_goal_and_macros(tdee, goal_choice, focus_choice):
    """
    Adjusts target calories (-400 deficit / +300 surplus / 0 maintenance)
    and calculates Protein, Carbs, and Fat targets in grams.
    """
    if goal_choice == 1:
        goal_name = "Weight Loss (Deficit)"
        target_calories = max(1200.0, round(tdee - 400, 2))
        p_pct, c_pct, f_pct = 0.40, 0.35, 0.25
    elif goal_choice == 2:
        goal_name = "Muscle Gain (Surplus)"
        target_calories = round(tdee + 300, 2)
        p_pct, c_pct, f_pct = 0.30, 0.45, 0.25
    else:
        goal_name = "Maintenance"
        target_calories = round(tdee, 2)
        p_pct, c_pct, f_pct = 0.25, 0.50, 0.25

    if focus_choice == 1:
        training_focus = "Heavy Weight Lifting"
        p_pct += 0.05
        f_pct -= 0.05
    elif focus_choice == 2:
        training_focus = "Cardio & Endurance Focus"
        c_pct += 0.05
        f_pct -= 0.05
    else:
        training_focus = "Balanced Training"

    protein_g = round((target_calories * p_pct) / 4, 1)
    carbs_g = round((target_calories * c_pct) / 4, 1)
    fats_g = round((target_calories * f_pct) / 9, 1)

    return {
        "goal_name": goal_name,
        "training_focus": training_focus,
        "target_calories": target_calories,
        "protein_g": protein_g,
        "carbs_g": carbs_g,
        "fats_g": fats_g,
    }


def calculate_meal_breakdown(target_calories, protein_g, carbs_g, fats_g):
    """Partitions daily totals across 4 daily meals (30% / 35% / 15% / 20%)."""
    meal_splits = [
        ("Breakfast (30%)", 0.30),
        ("Lunch (35%)", 0.35),
        ("Pre/Post-Workout Snack (15%)", 0.15),
        ("Dinner (20%)", 0.20),
    ]
    meals = []
    for label, ratio in meal_splits:
        meals.append({
            "meal": label,
            "calories": round(target_calories * ratio, 1),
            "protein": round(protein_g * ratio, 1),
            "carbs": round(carbs_g * ratio, 1),
            "fats": round(fats_g * ratio, 1),
        })
    return meals


# ==============================================================================
# MODULE 2: Dynamic Workout Split Generator (Lead: Pratyush Singh)
# ==============================================================================
WORKOUT_SPLITS = {
    1: {
        "title": "1-Day Full Body Foundation Split",
        "schedule": [
            "Day 1 (Full Body): Squats, Bench Press, Barbell Rows, Overhead Press, Planks"
        ],
    },
    2: {
        "title": "2-Day Full Body Conditioning / Maintenance Split",
        "schedule": [
            "Day 1 (Full Body A): Squats, Bench Press, Lat Pulldowns, Shoulder Press, Core",
            "Day 2 (Full Body B): Deadlifts, Incline Dumbbell Press, Seated Rows, Lunges, Abs",
        ],
    },
    3: {
        "title": "3-Day Classic Push / Pull / Legs (PPL)",
        "schedule": [
            "Day 1 (Push): Bench Press, Overhead Press, Incline Dumbbell Press, Tricep Pushdowns",
            "Day 2 (Pull): Deadlifts, Pull-Ups/Lat Pulldowns, Barbell Rows, Bicep Curls",
            "Day 3 (Legs & Core): Barbell Squats, Romanian Deadlifts, Leg Press, Calf Raises, Planks",
        ],
    },
    4: {
        "title": "4-Day Upper / Lower Hypertrophy Split",
        "schedule": [
            "Day 1 (Upper Strength): Bench Press, Barbell Rows, Overhead Press, Pull-ups",
            "Day 2 (Lower Strength): Squats, Romanian Deadlifts, Leg Extensions, Calf Raises",
            "Day 3 (Upper Hypertrophy): Incline Press, Cable Rows, Lateral Raises, Arms Superset",
            "Day 4 (Lower Hypertrophy): Front Squats/Leg Press, Hip Thrusts, Hamstring Curls, Abs",
        ],
    },
    5: {
        "title": "5-Day Hybrid Upper/Lower + PPL Split",
        "schedule": [
            "Day 1 (Upper Strength): Bench Press, Barbell Rows, Overhead Press, Pull-Ups",
            "Day 2 (Lower Strength): Squats, Romanian Deadlifts, Leg Press, Calf Raises",
            "Day 3 (Push Hypertrophy): Incline Dumbbell Press, Cable Flyes, Lateral Raises, Triceps",
            "Day 4 (Pull Hypertrophy): Lat Pulldowns, Chest-Supported Rows, Face Pulls, Biceps",
            "Day 5 (Legs & Core): Hack Squats, Walking Lunges, Hamstring Curls, Hanging Leg Raises",
        ],
    },
    6: {
        "title": "6-Day High-Volume PPL (2x Frequency)",
        "schedule": [
            "Day 1 (Push A - Strength): Flat Bench Press, Standing OHP, Dips, Tricep Extensions",
            "Day 2 (Pull A - Strength): Deadlifts, Weighted Pull-Ups, Barbell Rows, Hammer Curls",
            "Day 3 (Legs A - Strength): Back Squats, Leg Press, Leg Curls, Standing Calf Raises",
            "Day 4 (Push B - Hypertrophy): Incline Press, Arnold Press, Cable Lateral Raises, Pushdowns",
            "Day 5 (Pull B - Hypertrophy): Seated Cable Rows, Lat Pulldowns, Rear Delt Flyes, Preacher Curls",
            "Day 6 (Legs B - Hypertrophy): Front Squats, Romanian Deadlifts, Leg Extensions, Core Circuit",
        ],
    },
    7: {
        "title": "7-Day High-Volume PPL (2x Frequency) + Active Recovery",
        "schedule": [
            "Day 1 (Push A - Strength): Flat Bench Press, Standing OHP, Dips, Tricep Extensions",
            "Day 2 (Pull A - Strength): Deadlifts, Weighted Pull-Ups, Barbell Rows, Hammer Curls",
            "Day 3 (Legs A - Strength): Back Squats, Leg Press, Leg Curls, Standing Calf Raises",
            "Day 4 (Push B - Hypertrophy): Incline Press, Arnold Press, Cable Lateral Raises, Pushdowns",
            "Day 5 (Pull B - Hypertrophy): Seated Cable Rows, Lat Pulldowns, Rear Delt Flyes, Preacher Curls",
            "Day 6 (Legs B - Hypertrophy): Front Squats, Romanian Deadlifts, Leg Extensions, Core Circuit",
            "Day 7 (Active Recovery): 30 mins Low-Intensity Cardio, Mobility Stretching & Foam Rolling",
        ],
    },
}


def assign_workout_split(gym_days, training_focus):
    """Selects the structured weekly workout routine for 1-7 days."""
    split = WORKOUT_SPLITS.get(gym_days, WORKOUT_SPLITS[3])
    note = (
        "Add 20-30 mins steady-state cardio after lifting or on rest days."
        if training_focus == "Cardio & Endurance Focus"
        else "Add 10-15 mins light cardio warm-up/conditioning (2x/week)."
    )
    return {
        "split_title": split["title"],
        "schedule": split["schedule"],
        "cardio_note": note,
    }


# ==============================================================================
# MODULE 3: CSV Profile Storage (Lead: Daksh Sharma)
# ==============================================================================
CSV_FIELDNAMES = [
    "user_id",
    "name",
    "age",
    "gender",
    "weight_kg",
    "height_cm",
    "gym_days",
    "goal_name",
    "training_focus",
    "bmr",
    "tdee",
    "target_calories",
    "protein_g",
    "carbs_g",
    "fats_g",
    "split_title",
    "last_updated",
]


def initialize_csv():
    """Creates permanent.csv with headers if it does not already exist."""
    if not os.path.exists(CSV_FILE):
        with open(CSV_FILE, mode="w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=CSV_FIELDNAMES)
            writer.writeheader()


def load_all_profiles():
    """Reads all stored user records from permanent.csv."""
    initialize_csv()
    with open(CSV_FILE, mode="r", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        return list(reader)


def find_profile_by_id(user_id):
    """Looks up a specific user record by user_id."""
    for row in load_all_profiles():
        if row["user_id"].strip().lower() == user_id.strip().lower():
            return row
    return None


def upsert_profile(record):
    """Inserts a new user profile or updates an existing profile in permanent.csv."""
    initialize_csv()
    rows = load_all_profiles()
    updated = False

    row_data = {field: record.get(field, "") for field in CSV_FIELDNAMES}
    for idx, row in enumerate(rows):
        if row["user_id"].strip().lower() == str(record["user_id"]).strip().lower():
            rows[idx] = row_data
            updated = True
            break

    if not updated:
        rows.append(row_data)

    with open(CSV_FILE, mode="w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=CSV_FIELDNAMES)
        writer.writeheader()
        writer.writerows(rows)


# ==============================================================================
# MODULE 6: Progress & Goal Reporter (Lead: Daksh Sharma)
# ==============================================================================
def format_report_text(profile):
    """Formats the complete milestone fitness & diet summary string."""
    meals = calculate_meal_breakdown(
        float(profile["target_calories"]),
        float(profile["protein_g"]),
        float(profile["carbs_g"]),
        float(profile["fats_g"]),
    )
    split_info = assign_workout_split(int(profile["gym_days"]), profile["training_focus"])

    p_kcal = round(float(profile["protein_g"]) * 4)
    c_kcal = round(float(profile["carbs_g"]) * 4)
    f_kcal = round(float(profile["fats_g"]) * 9)

    lines = [
        "=" * 66,
        "SMART GYM WORKOUT & DIET PLANNER - MILESTONE REPORT",
        "=" * 66,
        f"Generated On    : {profile['last_updated']}",
        f"User ID         : {profile['user_id']} | Name: {profile['name']}",
        f"Biometrics      : {profile['age']} yrs | {profile['gender']} | {profile['weight_kg']} kg | {profile['height_cm']} cm",
        f"Weekly Schedule : {profile['gym_days']} Days/Week | Focus: {profile['training_focus']}",
        "-" * 66,
        "1. CALORIC & METABOLIC SUMMARY",
        f"   Basal Metabolic Rate (BMR)  : {profile['bmr']} kcal/day",
        f"   Maintenance TDEE            : {profile['tdee']} kcal/day",
        f"   Active Fitness Goal         : {profile['goal_name']}",
        f"   Target Daily Calorie Intake : {profile['target_calories']} kcal/day",
        "-" * 66,
        "2. DAILY MACRO-NUTRIENT TARGETS",
        f"   Protein : {profile['protein_g']} g ({p_kcal} kcal)",
        f"   Carbs   : {profile['carbs_g']} g ({c_kcal} kcal)",
        f"   Fats    : {profile['fats_g']} g ({f_kcal} kcal)",
        "-" * 66,
        "3. RECOMMENDED DAILY MEAL CALORIE & MACRO DISTRIBUTION",
    ]
    for m in meals:
        lines.append(
            f"   {m['meal']:<30}: {m['calories']:>6.1f} kcal | "
            f"P: {m['protein']:>5.1f}g | C: {m['carbs']:>5.1f}g | F: {m['fats']:>4.1f}g"
        )

    lines.extend([
        "-" * 66,
        f"4. ASSIGNED WORKOUT SPLIT: {split_info['split_title']}",
    ])
    for day_plan in split_info["schedule"]:
        lines.append(f"   {day_plan}")
    lines.append(f"   * Cardio Recommendation: {split_info['cardio_note']}")
    lines.append("=" * 66)
    return "\n".join(lines)


def export_text_report(profile):
    """Exports the formatted report to fitness_reports/<user_id>_fitness_report.txt."""
    os.makedirs(REPORTS_DIR, exist_ok=True)
    safe_id = "".join(c for c in str(profile["user_id"]) if c.isalnum() or c in ("-", "_"))
    filepath = os.path.join(REPORTS_DIR, f"{safe_id}_fitness_report.txt")
    report_str = format_report_text(profile)
    with open(filepath, mode="w", encoding="utf-8") as f:
        f.write(report_str + "\n")
    return filepath


def export_macro_chart(profile):
    """Generates an optional Matplotlib pie chart of daily macro calories."""
    if not MATPLOTLIB_AVAILABLE:
        print(" [Info] Matplotlib is not installed. Skipping PNG chart generation.")
        return None

    os.makedirs(REPORTS_DIR, exist_ok=True)
    safe_id = "".join(c for c in str(profile["user_id"]) if c.isalnum() or c in ("-", "_"))
    chart_path = os.path.join(REPORTS_DIR, f"{safe_id}_macros_chart.png")

    p_kcal = float(profile["protein_g"]) * 4
    c_kcal = float(profile["carbs_g"]) * 4
    f_kcal = float(profile["fats_g"]) * 9

    labels = [
        f"Protein ({profile['protein_g']}g)",
        f"Carbs ({profile['carbs_g']}g)",
        f"Fats ({profile['fats_g']}g)",
    ]
    sizes = [p_kcal, c_kcal, f_kcal]
    colors = ["#2b5c8f", "#4ea8de", "#f4a261"]

    plt.figure(figsize=(6, 5))
    plt.pie(sizes, labels=labels, autopct="%1.1f%%", startangle=140, colors=colors)
    plt.title(f"Daily Macro Distribution - {profile['name']} ({profile['target_calories']} kcal)")
    plt.tight_layout()
    plt.savefig(chart_path)
    plt.close()
    return chart_path


# ==============================================================================
# MODULE 7: Central Navigation System (Lead: Prasukk Jain)
# ==============================================================================
def create_or_update_workflow():
    print("\n--- CREATE / UPDATE FITNESS PROFILE ---")
    user_id = get_valid_string("Enter User / Enrollment ID (e.g., S26CSEU2937): ")
    name = get_valid_string("Enter Full Name: ")
    age = get_valid_int("Enter Age (14 - 90 years): ", 14, 90)
    gender = get_valid_gender()
    weight_kg = get_valid_float("Enter Body Weight in kg (30 - 250): ", 30.0, 250.0)
    height_cm = get_valid_float("Enter Height in cm (120 - 230): ", 120.0, 230.0)
    gym_days = get_valid_int("Enter Available Gym Days per Week (1 - 7): ", 1, 7)

    print("\nSelect Fitness Goal:")
    print("  1. Weight Loss (Deficit: -400 kcal)")
    print("  2. Muscle Gain (Surplus: +300 kcal)")
    print("  3. Maintenance (0 kcal adjustment)")
    goal_choice = get_valid_int("Enter Goal Choice (1-3): ", 1, 3)

    print("\nSelect Training Focus Mode:")
    print("  1. Heavy Weight Lifting (+5% Protein)")
    print("  2. Cardio & Endurance Focus (+5% Carbs)")
    print("  3. Balanced Training (Standard Macros)")
    focus_choice = get_valid_int("Enter Focus Choice (1-3): ", 1, 3)

    bmr = calculate_bmr(gender, weight_kg, height_cm, age)
    tdee = calculate_tdee(bmr, gym_days)
    macro_data = customize_goal_and_macros(tdee, goal_choice, focus_choice)
    split_data = assign_workout_split(gym_days, macro_data["training_focus"])

    profile = {
        "user_id": user_id,
        "name": name,
        "age": age,
        "gender": gender,
        "weight_kg": round(weight_kg, 1),
        "height_cm": round(height_cm, 1),
        "gym_days": gym_days,
        "goal_name": macro_data["goal_name"],
        "training_focus": macro_data["training_focus"],
        "bmr": bmr,
        "tdee": tdee,
        "target_calories": macro_data["target_calories"],
        "protein_g": macro_data["protein_g"],
        "carbs_g": macro_data["carbs_g"],
        "fats_g": macro_data["fats_g"],
        "split_title": split_data["split_title"],
        "last_updated": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    }

    upsert_profile(profile)
    report_path = export_text_report(profile)

    print("\n" + format_report_text(profile))
    print(f"[Success] Profile saved to '{CSV_FILE}' & exported to '{report_path}'")

    chart_opt = get_valid_string("Generate PNG Macro Pie Chart? (y/n): ").lower()
    if chart_opt in ("y", "yes"):
        chart_path = export_macro_chart(profile)
        if chart_path:
            print(f"[Success] Macro chart saved to '{chart_path}'")


def search_and_export_workflow():
    print("\n--- LOOKUP & EXPORT USER PROFILE ---")
    user_id = get_valid_string("Enter User ID to search: ")
    profile = find_profile_by_id(user_id)
    if not profile:
        print(f" [Not Found] No profile found for User ID '{user_id}'.")
        return

    print("\n" + format_report_text(profile))
    report_path = export_text_report(profile)
    print(f"[Success] Fresh report exported to '{report_path}'")


def view_all_profiles_workflow():
    print("\n--- ALL REGISTERED PROFILES (permanent.csv) ---")
    profiles = load_all_profiles()
    if not profiles:
        print(" [Info] No profiles stored yet.")
        return

    header = f"{'User ID':<14} | {'Name':<18} | {'Goal':<22} | {'Target kcal':<12} | {'Days':<4} | {'Split'}"
    print("-" * len(header))
    print(header)
    print("-" * len(header))
    for p in profiles:
        print(
            f"{p['user_id']:<14} | {p['name']:<18} | {p['goal_name']:<22} | "
            f"{p['target_calories']:<12} | {p['gym_days']:<4} | {p['split_title']}"
        )
    print("-" * len(header))


def main():
    initialize_csv()
    while True:
        print("\n====================================================")
        print("   SMART GYM WORKOUT & DIET PLANNER (2026CSAE100)   ")
        print("====================================================")
        print("  1. Create / Update Fitness Profile & Generate Plan")
        print("  2. Search Profile by User ID & Export .TXT Report")
        print("  3. View All Stored Profiles (CSV Database)")
        print("  4. Exit")
        print("====================================================")

        choice = get_valid_int("Select an option (1-4): ", 1, 4)
        if choice == 1:
            create_or_update_workflow()
        elif choice == 2:
            search_and_export_workflow()
        elif choice == 3:
            view_all_profiles_workflow()
        elif choice == 4:
            print("Exiting Smart Gym Workout & Diet Planner. Stay consistent!")
            break


if __name__ == "__main__":
    main()
