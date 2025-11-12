from pulp import LpProblem, LpMinimize, LpVariable, lpSum, LpMaximize

problem = LpProblem("Max_Profit", LpMaximize)

x1 = LpVariable("Cookies_type_1", 0, None, cat='Integer')
x2 = LpVariable("Cookies_type_2", 0, None, cat='Integer')
problem += x1*250 + x2*200 <= 2000  # Flour
problem += x1*200 + x2*150 <= 1000  # Butter
problem += x1*100 + x2*250 <= 1000  # Sugar

problem += 30 * x1 + 35 * x2

problem.solve()

for x in problem.variables():
    print(x.name, "=", x.varValue)
print("Profit:", problem.objective.value())
