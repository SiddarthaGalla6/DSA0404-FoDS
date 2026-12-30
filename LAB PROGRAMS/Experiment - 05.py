import numpy as np
car_models = ["Model A", "Model B", "Model C", "Model D", "Model E"]
fuel_efficiency = np.array([25.5, 30.2, 28.0, 34.8, 31.5])
average_efficiency = np.mean(fuel_efficiency)
model_1_idx = 0
model_2_idx = 3
improvement = ((fuel_efficiency[model_2_idx] - fuel_efficiency[model_1_idx]) / fuel_efficiency[model_1_idx]) * 100
print("Car Fuel Efficiency (MPG):")
for model, mpg in zip(car_models, fuel_efficiency):
    print(f"  {model:<8}: {mpg:.1f} mpg")
print(f"\nAverage Fuel Efficiency: {average_efficiency:.2f} mpg")
print(f"Percentage Improvement ({car_models[model_1_idx]} to {car_models[model_2_idx]}): {improvement:.2f}%")
