# python_-gp_-project
# Smart Gym Workout & Diet Planner (2026CSAE100)

A modular, terminal-based Python application built for **Computational Thinking and Programming (`2026CSAE100`)** at **Bennett University**. It automates Basal Metabolic Rate (BMR) and Total Daily Energy Expenditure (TDEE) calculations using the Mifflin-St Jeor equation, tunes daily macro-nutrient targets by fitness goal and training focus, maps weekly gym availability (1–7 days) into structured workout splits, persists user profiles in `permanent.csv`, and exports formatted `.txt` reports and optional macro pie charts.

---

## Key Features

* **Automated Metabolic Profiling:** Calculates BMR via the Mifflin-St Jeor formula and applies weekly activity multipliers (`1.2` to `1.725`) to compute TDEE.
* **Goal & Training Focus Customization:** Adjusts target calories for **Weight Loss** (`-400 kcal`, min `1200 kcal`), **Muscle Gain** (`+300 kcal`), or **Maintenance** (`0 kcal`), and shifts macro ratios for **Heavy Weight Lifting** (`+5%` protein, `-5%` fats) or **Cardio & Endurance Focus** (`+5%` carbs, `-5%` fats).
* **4-Meal Macro Breakdown:** Partitions daily calories and protein/carb/fat grams across Breakfast (`30%`), Lunch (`35%`), Pre/Post-Workout Snack (`15%`), and Dinner (`20%`).
* **Dynamic Weekly Workout Splits:** Maps `1–7` training days per week into structured routines—ranging from Full Body splits (`1–2` days) and Classic PPL (`3` days) to Upper/Lower Hypertrophy (`4` days), Hybrid Upper/Lower + PPL (`5` days), and High-Volume PPL + Recovery (`6–7` days).
* **Persistent CSV Database & Reporting:** Upserts profiles in `permanent.csv` without duplicating records, exports human-readable summaries to `fitness_reports/<user_id>_fitness_report.txt`, and optionally generates a Matplotlib macro pie chart (`fitness_reports/<user_id>_macros_chart.png`).
* **Input Validation & Crash Protection:** Uses bounded input loops and `try-except` blocks to handle invalid or out-of-range inputs cleanly.

---

## System Architecture (7 Modules)

| Module | Component | Responsibility | Lead |
| :--- | :--- | :--- | :--- |
| **Module 1** | Caloric Profile Calculator | Computes BMR and TDEE from biometrics and weekly training days | Prasukk Jain |
| **Module 2** | Dynamic Workout Split Generator | Maps `1–7` gym days to structured splits and cardio notes | Pratyush Singh |
| **Module 3** | CSV Profile Storage | Initializes, queries, and upserts user records in `permanent.csv` | Daksh Sharma |
| **Module 4** | Workout Goal Customizer | Applies calorie offsets, macro splits, training focus shifts, and meal breakdowns | Jayaditya Khatana |
| **Module 5** | Metric Input Validator | Enforces type and range checks for strings, gender, integers, and floats | Arnav Maheshwari |
| **Module 6** | Progress & Goal Reporter | Formats terminal/TXT reports and optional Matplotlib macro charts | Daksh Sharma |
| **Module 7** | Central Navigation System | Interactive CLI menu connecting profile creation, lookup, listing, and export | Prasukk Jain |

---

## Team Members (Batch 106 / Section S53)

* **Prasukk Jain** (`S26CSEU2937`) — Team Leader, Modules 1 & 7
* **Pratyush Singh** (`S26CSEU2889`) — Exercise Logic Dev, Module 2
* **Daksh Sharma** (`S26CSEU2926`) — File Data Architect, Modules 3 & 6
* **Arnav Maheshwari** (`S26CSEU2935`) — Rules & Exceptions, Module 5
* **Jayaditya Khatana** (`S26CSEU2936`) — Profile Designer, Module 4

---

## Project Structure

```text
.
├── main_fixed.py            # Main 7-module application
├── permanent.csv            # Persistent user profile database (auto-created on run)
├── requirements.txt         # Optional dependencies (matplotlib>=3.7.0)
├── README.md                # Project documentation
└── fitness_reports/         # Exported .txt reports and optional .png macro charts
