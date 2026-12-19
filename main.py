import tomllib

import numpy as np
import matplotlib.pyplot as plt

from data_processing import data_import
from interface import terminal

terminal.start()

with open("config.toml", "rb") as file:
    config = tomllib.load(file)

with open(config["files"]["drivers"], "rb") as file:
    drivers_config = tomllib.load(file)

frequency = np.array(
    np.geomspace(
        config["range"]["start"],
        config["range"]["stop"],
        config["range"]["samples"],
    ),
)
omega = frequency * 2 * np.pi

processed_drivers = data_import.load_all_drivers(
    drivers_config,
    frequency,
    config["csv"],
)

for i in range(0, 3):
    plt.plot(frequency, np.abs(processed_drivers[i]["impedance_magnitude"]))

plt.xscale("log")
plt.grid(True, which="both", ls="-")

plt.xlabel("frequency in Hertz")
plt.ylabel("impedance")
plt.show()

for i in range(0, 3):
    plt.plot(
        frequency,
        20 * np.log10(np.abs(processed_drivers[i]["acoustic_magnitude"])),
    )

plt.xscale("log")
plt.grid(True, which="both", ls="-")

plt.xlabel("frequency in Hertz")
plt.ylabel("amplitude in dB")
plt.show()

terminal.show_results(processed_drivers, frequency)
