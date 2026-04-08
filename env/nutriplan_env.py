from env.data import FOODS
from env.reward import calculate_reward
from env.tasks import TASKS


class NutriPlanEnv:
    def __init__(self, task="easy"):
        if task not in TASKS:
            raise ValueError(f"Invalid task: {task}")

        self.task = TASKS[task]
        self.reset()

    def reset(self):
        self.state = {
            "task": self.task,
            "meals": [],
            "total_calories": 0,
            "total_protein": 0,
            "total_carbs": 0,
            "total_fat": 0,
            "total_cost": 0,
        }
        return {"observation": self.state}

    def step(self, action):
        action_type = action.get("type")
        error = None

        if action_type == "add_meal":
            food_id = action.get("food_id")
            quantity = action.get("quantity", 1)

            food = next((f for f in FOODS if f["id"] == food_id), None)
            if food:
                self.state["meals"].append({
                    "food": food["name"],
                    "quantity": quantity
                })

                self.state["total_calories"] += food["cal"] * quantity
                self.state["total_protein"] += food["protein"] * quantity
                self.state["total_carbs"] += food["carbs"] * quantity
                self.state["total_fat"] += food["fat"] * quantity
                self.state["total_cost"] += food["cost"] * quantity
            else:
                error = f"Invalid food_id: {food_id}"

        elif action_type == "remove_last_meal":
            if self.state["meals"]:
                last_meal = self.state["meals"].pop()
                food = next((f for f in FOODS if f["name"] == last_meal["food"]), None)

                if food:
                    q = last_meal["quantity"]
                    self.state["total_calories"] -= food["cal"] * q
                    self.state["total_protein"] -= food["protein"] * q
                    self.state["total_carbs"] -= food["carbs"] * q
                    self.state["total_fat"] -= food["fat"] * q
                    self.state["total_cost"] -= food["cost"] * q
            else:
                error = "No meals to remove"

        done = action_type == "finalize_plan"
        reward = calculate_reward(self.state) if done else 0.0
        success = reward >= 0.5 if done else False

        return {
            "observation": self.state,
            "reward": reward,
            "done": done,
            "success": success,
            "error": error,
            "info": {}
        }

    def close(self):
        pass