import json
from env.nutriplan_env import NutriPlanEnv

TASK_NAME = "hard"
ENV_NAME = "nutriplan"
MODEL_NAME = "rule-based"
MAX_STEPS = 10


def simple_agent(state):
    calories = state.get("total_calories", 0)
    protein = state.get("total_protein", 0)

    if protein < 80:
        return {"type": "add_meal", "food_id": 2, "quantity": 1}

    if calories < 1700:
        return {"type": "add_meal", "food_id": 1, "quantity": 1}

    return {"type": "finalize_plan"}


def main():
    env = None
    rewards = []
    steps_taken = 0
    success = False

    print(f"[START] task={TASK_NAME} env={ENV_NAME} model={MODEL_NAME}")

    try:
        env = NutriPlanEnv(task=TASK_NAME)
        result = env.reset()
        state = result["observation"]

        for step in range(1, MAX_STEPS + 1):
            action = simple_agent(state)
            result = env.step(action)

            state = result.get("observation", {})
            reward = float(result.get("reward", 0.0))
            done = bool(result.get("done", False))
            error = result.get("error", None)

            rewards.append(reward)
            steps_taken = step

            action_str = json.dumps(action)
            done_str = str(done).lower()
            error_str = error if error is not None else "null"

            # ✅ FINAL CLEAN PRINT (NO STRIP)
            print(f"[STEP] step={step} action={action_str} reward={reward:.2f} done={done_str} error={error_str}")

            if done:
                success = reward >= 0.5
                break

    except Exception:
        success = False

    finally:
        if env is not None:
            try:
                env.close()
            except Exception:
                pass

        rewards_str = ",".join(f"{r:.2f}" for r in rewards)

        # ✅ FINAL CLEAN END PRINT
        print(f"[END] success={str(success).lower()} steps={steps_taken} rewards={rewards_str}")


if __name__ == "__main__":
    main()