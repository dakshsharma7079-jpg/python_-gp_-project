# Smart Gym Workout & Diet Planner - Milestone 1 Prototype
def calculate_fitness_profile(gender, weight, height, age, goal, gym_days):
    if gender.lower() == "male":
        bmr = (10 * weight) + (6.25 * height) - (5 * age) + 5
    else:
        bmr = (10 * weight) + (6.25 * height) - (5 * age) - 161

    if gym_days <= 2:
        activity_multiplier = 1.2
    elif gym_days <= 4:
        activity_multiplier = 1.375
    else:
        activity_multiplier = 1.55

    tdee = bmr * activity_multiplier

    if goal == "1":  # Weight Loss
        target_cal = tdee - 400
        p_pct, c_pct, f_pct = 0.40, 0.35, 0.25
        goal_name = "Weight Loss (Deficit)"
    elif goal == "2":  # Muscle Gain
        target_cal = tdee + 300
        p_pct, c_pct, f_pct = 0.30, 0.45, 0.25
        goal_name = "Muscle Gain (Surplus)"
    else:
        target_cal = tdee
        p_pct, c_pct, f_pct = 0.25, 0.50, 0.25
        goal_name = "Maintenance"

    protein_g = (target_cal * p_pct) / 4
    carbs_g = (target_cal * c_pct) / 4
    fats_g = (target_cal * f_pct) / 9

    if gym_days <= 2:
        split_suggestion = "2-Day Maintenance Plan: Full Body Workout Focus."
    elif gym_days == 3:
        split_suggestion = "3-Day Classic Split: Push / Pull / Legs (PPL Distribution)."
    elif gym_days == 4:
        split_suggestion = "4-Day Hypertrophy Split: Upper Body / Lower Body Alternating."
    else:
        split_suggestion = "5-6 Day Advanced Split: Chest-Triceps / Back-Biceps / Legs-Shoulders."

    print(f"\nFITNESS PROFILE SUMMARY: {goal_name}")
    print(f"  Target Daily Calorie Goal : {target_cal:.2f} kcal")
    print(f"  Protein: {protein_g:.1f}g | Carbs: {carbs_g:.1f}g | Fats: {fats_g:.1f}g")
    print(f"  SUGGESTED PROGRAM: {split_suggestion}")


def main():
    gender = input("Gender (Male/Female): ")
    weight = float(input("Weight (kg): "))
    height = float(input("Height (cm): "))
    age = int(input("Age: "))
    goal = input("Goal (1=Weight Loss, 2=Muscle Gain, 3=Maintenance): ")
    gym_days = int(input("Gym days per week (1-7): "))
    calculate_fitness_profile(gender, weight, height, age, goal, gym_days)


if __name__ == "__main__":
    main()
