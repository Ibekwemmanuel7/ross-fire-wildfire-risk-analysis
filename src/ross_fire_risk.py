def wildfire_risk(
    wind,
    humidity,
    temperature,
    sensitivity
):

    risk = (
        wind * 0.4 +
        (100 - humidity) * 0.4 +
        temperature * 0.2 +
        sensitivity / 1000
    )

    return risk


fuel1 = 29167
fuel4 = 10000
fuel101 = 14667
fuel145 = 5000

print("\nRoss Fire Risk Scenarios")
print("=" * 60)

wind = 30
humidity = 15
temperature = 104

for name, sensitivity in [
    ("Fuel 1", fuel1),
    ("Fuel 4", fuel4),
    ("Fuel 101", fuel101),
    ("Fuel 145", fuel145)
]:

    score = wildfire_risk(
        wind,
        humidity,
        temperature,
        sensitivity
    )

    print(
        f"{name}: "
        f"Risk Score = {score:.2f}"
    )
