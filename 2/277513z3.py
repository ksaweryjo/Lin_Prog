from pulp import LpProblem, LpMinimize, LpVariable, lpSum

problem = LpProblem("Min_Unused_Ingredients", LpMinimize)

x1 = LpVariable("Tortilla_chicken_tomato", 0, None, cat='Integer')
x2 = LpVariable("Tortilla_chicken_mozzarella", 0, None, cat='Integer')
x3 = LpVariable("Chicken_mozzarella_tomato", 0, None, cat='Integer')
x4 = LpVariable("Tortilla_tomato_mozzarella", 0, None, cat='Integer')

problem += x1 + x2 + x4 <= 4  # Tortillas
problem += 200*x1 + 250*x2 + 125*x3 <= 1000  # Chicken
problem += x1 + x3 + x4 <= 5  # Tomatoes
problem += 125*x2 + 125*x3 + 125*x4 <= 500  # Mozzarella

problem += 6.99 * (4 - (x1 + x2 + x4))/4 + 19.99 * (1000 - (200*x1 + 250*x2 + 125*x3))/1000 + 3.5 * (5 - (x1 + x3 + x4)) + 3.99 * (500 - (125*x2 + 125*x3 + 125*x4))/125

problem.solve()

for x in problem.variables():
    print(x.name, "=", x.varValue)
print("Koszt (min):", problem.objective.value())
