import matplotlib.pyplot as plt

models = ["1", "4", "101", "145"]

sensitivity = [
    29167,
    10000,
    14667,
    5000
]

plt.figure(figsize=(8,5))

plt.bar(models, sensitivity)

plt.title("Fuel Weather Sensitivity")
plt.xlabel("Fuel Model")
plt.ylabel("Sensitivity Index")

plt.tight_layout()

plt.savefig(
    "figures/sensitivity_comparison.png",
    dpi=300
)

plt.show()