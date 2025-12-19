from pulp import *


prob = LpProblem("Optimization_of_Beverage_Production", LpMaximize)

lemonade = LpVariable("Lemonade", lowBound=0, cat='Integer')
fruit_juice = LpVariable("Fruit_Juice", lowBound=0, cat='Integer')

prob += lemonade + fruit_juice, "Total_Production"

prob += 2*lemonade + 1*fruit_juice <= 100, "Water_Constraint"
prob += 1*lemonade <= 50, "Sugar_Constraint"
prob += 1*lemonade <= 30, "Lemon_Juice_Constraint"

prob += 2*fruit_juice <= 40, "Fruit_Puree_Constraint"

prob.solve(PULP_CBC_CMD(msg=0))

print(f"\nЛимонад: {int(value(lemonade))} од.")
print(f"Фруктовий сік: {int(value(fruit_juice))} од.")
print(f"Максимум: {int(value(prob.objective))} од.\n")