import pulp
problem = pulp.LpProblem("Maksymalizacja_tokenów", pulp.LpMaximize)
pakiet_500 = pulp.LpVariable("pakiet_500", lowBound=0, cat='Integer')
pakiet_100 = pulp.LpVariable("pakiet_100", lowBound=0, cat='Integer')
pakiet_300 = pulp.LpVariable("pakiet_200", lowBound=0, cat='Integer')
problem += 500 * pakiet_500 + 100 * pakiet_100 + 300 * pakiet_300, "Maksymalizacja liczby tokenów"
problem += 35 * pakiet_500 + 10 * pakiet_100 + 21.5 * pakiet_300 <= 200, "Ograniczenie budżetu"
problem.solve()
print("Status:",pulp.LpStatus[problem.status])
print("Liczba pakietów 500 tokenów =", pakiet_500.varValue)
print("Liczba pakietów 100 tokenów =", pakiet_100.varValue)
print("Liczba pakietów 300 tokenów =", pakiet_300.varValue)
print("Liczba zakupionych tokenów =", pulp.value(problem.objective))