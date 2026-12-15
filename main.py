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

frequency = np.array(np.geomspace(config["range"]["start"], config["range"]["stop"], config["range"]["samples"]))
measurement_data = data_import.load_all_drivers(measurements, frequency)

for data in measurement_data:
    print(f"name: {data["name"]}")
    print("")
    print(f"impedance: {data["impedance"]}")
    print("")
    print(f"acoustic response: {data["acoustic_response"]}")
    print("")
    print("-" * 100)
    print("")