from pulp import LpProblem, LpMinimize, LpVariable, lpSum, LpMaximize

dual_problem = LpProblem("Min_Cost", LpMinimize)

# Zmienne bedą reprezentować koszt skłądników
y1 = LpVariable("Flour", 0, None)
y2 = LpVariable("Butter", 0, None)
y3 = LpVariable("Sugar", 0, None)

# Ograniczenia "zaspokajają" cenę minimalną ciastek
# Suma kosztów zrobienia ciastek musi wynosić co najmniej jego cenie
dual_problem += 250 * y1 + 200 * y2 + 100 * y3 >= 30
dual_problem += 200 * y1 + 150 * y2 + 250 * y3 >= 35

# Minimalizuje koszt wyprodukowania cistek
dual_problem += 2000 * y1 + 1000 * y2 + 1000 * y3

dual_problem.solve()

for y in dual_problem.variables():
    print(y.name, "=", y.varValue)
print("Koszt:", dual_problem.objective.value())