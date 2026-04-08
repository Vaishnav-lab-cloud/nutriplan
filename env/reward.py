# Deterministic reward ensures reproducible evaluation

def calculate_reward(state):
    target_calories = 2000
    target_protein = 120
    target_carbs = 250
    target_fat = 70
    budget_limit = 500

    cal_score = max(0, 1 - abs(state["total_calories"] - target_calories) / 2000) * 0.4
    protein_score = max(0, 1 - abs(state["total_protein"] - target_protein) / 120) * 0.2
    carbs_score = max(0, 1 - abs(state["total_carbs"] - target_carbs) / 250) * 0.2
    fat_score = max(0, 1 - abs(state["total_fat"] - target_fat) / 70) * 0.1

    budget_score = 0.1 if state["total_cost"] <= budget_limit else 0

    total = cal_score + protein_score + carbs_score + fat_score + budget_score
    return max(0.0, min(total, 1.0))