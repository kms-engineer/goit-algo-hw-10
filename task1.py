from pulp import LpMaximize, LpProblem, LpVariable, LpStatus, value, PULP_CBC_CMD

# Create the optimization model
model = LpProblem(name="beverage-production", sense=LpMaximize)

# Define decision variables (non-negative integers)
lemonade = LpVariable(name="lemonade", lowBound=0, cat="Integer")
fruit_juice = LpVariable(name="fruit_juice", lowBound=0, cat="Integer")

# Objective function: maximize total production
model += lemonade + fruit_juice, "Total Production"

# Resource constraints
# Water: 100 units available (lemonade needs 2, fruit juice needs 1)
model += 2 * lemonade + 1 * fruit_juice <= 100, "Water Constraint"

# Sugar: 50 units available (lemonade needs 1)
model += 1 * lemonade <= 50, "Sugar Constraint"

# Lemon juice: 30 units available (lemonade needs 1)
model += 1 * lemonade <= 30, "Lemon Juice Constraint"

# Fruit puree: 40 units available (fruit juice needs 2)
model += 2 * fruit_juice <= 40, "Fruit Puree Constraint"

# Solve the problem (msg=False to suppress solver output)
status = model.solve(PULP_CBC_CMD(msg=False))

# Output results
print(f"\nStatus: {LpStatus[status]}")
print(f"\nOptimal Production:")
print(f"  Lemonade:    {int(value(lemonade))} units")
print(f"  Fruit Juice: {int(value(fruit_juice))} units")
print(f"\nTotal Products: {int(value(model.objective))} units")
