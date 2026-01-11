from pulp import LpMaximize, LpProblem, LpVariable, value

# створюємо задачу максимізації
model = LpProblem("Production_Optimization", LpMaximize)

# змінні (кількість продуктів)
lemonade = LpVariable("Lemonade", lowBound=0, cat="Integer")
juice = LpVariable("Fruit_Juice", lowBound=0, cat="Integer")

# цільова функція
model += lemonade + juice, "Maximize_total_production"

# обмеження ресурсів
model += 2 * lemonade + 1 * juice <= 100, "Water_constraint"
model += lemonade <= 50, "Sugar_constraint"
model += lemonade <= 30, "Lemon_juice_constraint"
model += 2 * juice <= 40, "Fruit_puree_constraint"

# розв'язуємо модель
model.solve()

# результати
print("Оптимальна кількість лимонаду:", lemonade.varValue)
print("Оптимальна кількість фруктового соку:", juice.varValue)
print("Максимальна загальна кількість продуктів:", value(model.objective))
