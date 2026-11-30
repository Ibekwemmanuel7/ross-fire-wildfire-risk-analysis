import pandas as pd
import pyretechnics.fuel_models as fm

fuel_models = [1, 4, 101, 145]

rows = []

for model_num in fuel_models:

    fuel = fm.get_fuel_model(model_num)

    rows.append({
        "Fuel_Model": model_num,
        "Depth": fuel["delta"],
        "Fuel_Load": fuel["w_o"][0],
        "Sigma": fuel["sigma"][0],
        "Moisture_Extinction": fuel["M_x"][0],
        "Dynamic": fuel["dynamic"]
    })

df = pd.DataFrame(rows)

print(df)

df.to_csv("data/fuel_model_comparison.csv", index=False)

print("\nSaved to data/fuel_model_comparison.csv")