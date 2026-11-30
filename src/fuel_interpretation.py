import pyretechnics.fuel_models as fm

fuel_models = [1, 4, 101, 145]

for model_num in fuel_models:

    fuel = fm.get_fuel_model(model_num)

    print("\n" + "=" * 50)
    print(f"Fuel Model {model_num}")
    print("=" * 50)

    print(f"Depth: {fuel['delta']}")
    print(f"Fuel Load: {fuel['w_o'][0]}")
    print(f"Sigma: {fuel['sigma'][0]}")
    print(f"Moisture Extinction: {fuel['M_x'][0]}")
    print(f"Dynamic Fuel: {fuel['dynamic']}")

    # Scientist interpretation
    if fuel["sigma"][0] > 3000:
        print("Interpretation: Fine flashy fuel, highly sensitive to weather.")
    elif fuel["sigma"][0] > 1500:
        print("Interpretation: Intermediate shrub/brush-type fuel.")
    else:
        print("Interpretation: Large woody fuels, slower drying and ignition.")