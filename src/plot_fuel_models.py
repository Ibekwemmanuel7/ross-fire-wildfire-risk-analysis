import matplotlib.pyplot as plt

models = ["1", "4", "101", "145"]

fuel_load = [
    0.034,
    0.230,
    0.0046,
    0.1653
]

plt.figure(figsize=(8,5))

plt.bar(
    models,
    fuel_load
)

plt.title("Fuel Load by Fuel Model")
plt.xlabel("Fuel Model")
plt.ylabel("Fuel Load")

plt.tight_layout()

plt.show()