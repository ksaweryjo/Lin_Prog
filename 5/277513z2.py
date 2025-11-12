from pulp import LpProblem, LpMinimize, LpVariable, lpSum, LpMaximize

problem = LpProblem("min", LpMinimize)

x1 = LpVariable("AB", 0, 1, cat=int)
x2 = LpVariable("AC", 0, 1, cat=int)
x3 = LpVariable("AD", 0, 1, cat=int)
x4 = LpVariable("AE", 0, 1, cat=int)
x5 = LpVariable("BC", 0, 1, cat=int)
x6 = LpVariable("BD", 0, 1, cat=int)
x7 = LpVariable("BE", 0, 1, cat=int)
x8 = LpVariable("CD", 0, 1, cat=int)
x9 = LpVariable("DE", 0, 1, cat=int)
x10 = LpVariable("DF", 0, 1, cat=int)
x11 = LpVariable("EF", 0, 1, cat=int)

# nie mam pojecia czemu wartosci nie sa int albo 0 chociaz ze mu nakazuje byc intem

problem += x1 + x2 + x3 + x4 == 1 # A

problem += x5+x6+x7-x1 == 0 # b - a
problem += x8 - x5 == 0 # c - bc
problem += x8-x2 == 0 # c - a

problem += x10 + x11 == 1

problem += x1 * 2 + x2 * 7 + x3 * 7 + x4 * 5 + x5 * 3 + x6 * 2 + x7 * 7 + x8 * 1 + x9 * 7 + x10 * 3 + x11 * 7

problem.solve()

for y in problem.variables():
    print(y.name, "=", y.varValue)
print("Cena:", problem.objective.value())