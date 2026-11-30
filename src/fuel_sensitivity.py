import pyretechnics.fuel_models as fm

models = [1, 4, 101, 145]

print("\nFuel Sensitivity Experiment")
print("=" * 60)

for model in models:

    fuel = fm.get_fuel_model(model)

    sigma = fuel["sigma"][0]
    mx = fuel["M_x"][0]

    sensitivity = sigma / mx

    print(
        f"Model {model}: "
        f"sigma={sigma:.0f}, "
        f"Mx={mx:.2f}, "
        f"sensitivity_index={sensitivity:.0f}"
    )