import pyretechnics.surface_fire as sf

heights = [0, 10, 20, 30, 40, 50]

print("\nCanopy Height Experiment")
print("=" * 60)

for height in heights:

    midflame = sf.calc_midflame_wind_speed(
        wind_speed_20ft=30,
        fuel_bed_depth=2,
        canopy_height=height,
        canopy_cover=0.5
    )

    print(
        f"Canopy Height = {height:2d} ft"
        f" --> Midflame Wind = {midflame:.3f}"
    )