import tomllib

import numpy as np
import matplotlib.pyplot as plt

from data_processing import data_import

with open("config.toml", "rb") as file:
    config = tomllib.load(file)

with open("measurements.toml", "rb") as file:
    measurements = tomllib.load(file)

frequency = np.array(np.geomspace(config["range"]["start"], config["range"]["stop"], config["range"]["samples"]))
measurement_data = data_import.load_all_drivers(measurements, frequency)

print(measurement_data)