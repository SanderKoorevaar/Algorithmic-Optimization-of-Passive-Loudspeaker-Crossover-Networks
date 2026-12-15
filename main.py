import tomllib

import numpy as np
import matplotlib.pyplot as plt

from data_processing import data_import
from interface import terminal

terminal.start()

with open("config.toml", "rb") as file:
    config = tomllib.load(file)

with open("measurements.toml", "rb") as file:
    measurements = tomllib.load(file)

frequency = np.array(np.geomspace(
    config["range"]["start"],
    config["range"]["stop"],
    config["range"]["samples"]
))
measurement_data = data_import.load_all_drivers(measurements, frequency, config["csv"])

for i in range(0, 3):
    plt.plot(frequency, np.abs(measurement_data[i]["impedance_magnitude"]))

plt.xscale("log")
plt.grid(True, which="both", ls="-")

plt.xlabel("frequency in Hertz")
plt.ylabel("impedance")
plt.show()

for i in range(0, 3):
    plt.plot(frequency, 20 * np.log10(np.abs(measurement_data[i]["acoustic_magnitude"])))

plt.xscale("log")
plt.grid(True, which="both", ls="-")

plt.xlabel("frequency in Hertz")
plt.ylabel("amplitude in dB")
plt.show()

for data in measurement_data:
    print(f"name: {data["name"]}")
    print("")
    print(f"impedance: {data["impedance"]}")
    print("")
    print(f"acoustic response: {data["acoustic_response"]}")
    print("")
    print("-" * 100)
    print("")