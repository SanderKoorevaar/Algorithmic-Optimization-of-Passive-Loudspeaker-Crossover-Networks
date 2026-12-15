from pathlib import Path

import numpy as np
import pandas as pd


def read_measurement(measurement_path, csv_separator=';', decimal_separator=','):
    file_type = Path(measurement_path).suffix.lower()

    match file_type:
        case '.csv':
            data = pd.read_csv(measurement_path, sep=csv_separator, decimal=decimal_separator)
        case '.xlsx' | '.xls':
            data = pd.read_excel(measurement_path)
        case _:
            raise ValueError(f"unsupported file type: {file_type}")

    return data.to_numpy(dtype=float)


def load_driver_data(driver_name, driver_data, frequency):
    interpolated_measurements = {}
    for measurement_type in driver_data:
        data = read_measurement(driver_data[measurement_type])

        if measurement_type.endswith("_phase"):
            data[:, 1] = np.unwrap(data[:, 1], period=360)

        if measurement_type == "acoustic_magnitude":
            data[:, 1] = 10 ** (data[:, 1] / 20)

        interpolated_measurements[measurement_type] = np.interp(
            frequency,
            data[:, 0],
            data[:, 1],
            left=np.nan,
            right=np.nan
        )

    impedance_magnitude = interpolated_measurements["impedance_magnitude"]
    impedance_phase = np.deg2rad(interpolated_measurements["impedance_phase"])
    complex_impedance = impedance_magnitude * np.exp(1j * impedance_phase)

    acoustic_magnitude = interpolated_measurements["acoustic_magnitude"]
    acoustic_phase = np.deg2rad(interpolated_measurements["acoustic_phase"])
    complex_acoustic_response = acoustic_magnitude * np.exp(1j * acoustic_phase)

    interpolated_data = {
        "name": driver_name,
        "impedance": complex_impedance,
        "acoustic_response": complex_acoustic_response
    }

    return interpolated_data


def load_all_drivers(measurements, frequency):
    measurement_data = []
    for driver_name, driver_data in measurements.items():
        measurement_data.append(load_driver_data(driver_name, driver_data, frequency))

    return measurement_data

# returned data structure:
# frequency                       NumPy array
# │
# measurement_data                List
# ├── [0]                         Dictionary
# │   ├── name                    String
# │   ├── impedance               Complex NumPy array
# │   └── acoustic_response       Complex NumPy array
# │
# ├── [1]                         Dictionary
# │   ├── name                    String
# │   ├── impedance               Complex NumPy array
# │   └── acoustic_response       Complex NumPy array
# │
# └── [2]                         Dictionary
#     ├── name                    String
#     ├── impedance               Complex NumPy array
#     └── acoustic_response       Complex NumPy array
