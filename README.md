---
sdk: docker
---
# NutriPlan: OpenEnv Nutrition Planning Environment
---
title: NutriPlan
emoji: 🥗
colorFrom: green
colorTo: blue
sdk: docker
pinned: false
---
## 🧠 Problem Statement

NutriPlan simulates a real-world nutrition planning problem where an AI agent must construct a daily meal plan that satisfies multiple constraints:

- Calorie target
- Macronutrient balance (protein, carbs, fat)
- Budget limits

The agent interacts with the environment using structured API-like actions and is evaluated based on how well it meets these constraints.

---

## 🚀 Key Features

- Real-world use case: nutrition planning (not a toy problem)
- Deterministic reward system (0–1 scale)
- Structured API-style actions
- Multi-task evaluation (easy, medium, hard)
- Fully Dockerized and reproducible
- Structured logging for automated evaluation

---

## 🧠 Tasks

### Easy
- Achieve calorie target

### Medium
- Achieve calorie + protein targets

### Hard
- Optimize full plan:
  - Calories
  - Protein, carbs, fat
  - Budget constraint

---

## ⚙️ Actions

The agent interacts with the environment using:

- `add_meal(food_id, quantity)`
- `remove_last_meal()`
- `finalize_plan()`

---

## 📊 Reward System

Deterministic scoring (0.0 → 1.0):

- Calorie alignment
- Macro balance
- Budget compliance

The environment is fully deterministic, ensuring reproducible evaluation without stochastic variance.

---

## ▶️ How to Run

### Run Locally

```bash
python inference.py