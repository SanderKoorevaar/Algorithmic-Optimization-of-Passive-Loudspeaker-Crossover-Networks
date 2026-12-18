from pathlib import Path

import numpy as np
import scipy.io
import pandas as pd


def read_measurement(
    measurement_path: str | Path,
    csv_separator: str = ';',
    decimal: str = ',',
) -> np.ndarray:
    file_type = Path(measurement_path).suffix.lower()

    match file_type:
        case '.csv':
            data = pd.read_csv(
                measurement_path,
                sep=csv_separator,
                decimal=decimal,
            ).to_numpy(dtype=float)

        case '.xlsx' | '.xls':
            data = pd.read_excel(
                measurement_path,
            ).to_numpy(dtype=float)

        case '.mat':
            mat = scipy.io.loadmat(
                measurement_path,
                spmatrix=False,
                squeeze_me=True,
                variable_names=["xdata", "ydata"],
            )

            data = np.column_stack((mat["xdata"], mat["ydata"])).astype(
                float,
                copy=False,
            )

        case _:
            raise ValueError(f"unsupported file type: {file_type}")

    return data


def load_driver_data(
    driver_name: str,
    driver_config: dict,
    frequency: np.ndarray,
    csv_settings: dict,
) -> dict[str, str | np.ndarray]:

    interpolated_measurements = {}
    for measurement_type, measurement_path in driver_config.items():
        # Keys starting with "_" are reserved for driver configuration metadata.
        if measurement_type.startswith("_"):
            continue

        measurement = read_measurement(
            measurement_path,
            csv_separator=csv_settings["separator"],
            decimal=csv_settings["decimal"],
        )

        # Unwrap phase before interpolation to avoid discontinuities at ±180°
        if measurement_type.endswith("_phase"):
            measurement[:, 1] = np.unwrap(measurement[:, 1], period=360)

        if measurement_type == "acoustic_magnitude":
            measurement[:, 1] = 10 ** (measurement[:, 1] / 20)

        interpolated_measurements[measurement_type] = np.interp(
            frequency,
            measurement[:, 0],
            measurement[:, 1],
            left=np.nan,
            right=np.nan,
        )

        print(f"imported {driver_name}: {measurement_type}")

    impedance_magnitude = interpolated_measurements["impedance_magnitude"]
    impedance_phase = interpolated_measurements["impedance_phase"]
    complex_impedance = impedance_magnitude * np.exp(1j * np.deg2rad(impedance_phase))

    acoustic_magnitude = interpolated_measurements["acoustic_magnitude"]
    acoustic_phase = interpolated_measurements["acoustic_phase"]
    complex_acoustic_response = acoustic_magnitude * np.exp(
        1j * np.deg2rad(acoustic_phase),
    )

    processed_driver = {
        "name": driver_name,
        "impedance": complex_impedance,  # Ω
        "acoustic_response": complex_acoustic_response,  # linear amplitude ratio
        "impedance_magnitude": impedance_magnitude,  # Ω
        "impedance_phase": impedance_phase,  # degree
        "acoustic_magnitude": acoustic_magnitude,  # Linear amplitude ratio
        "acoustic_phase": acoustic_phase,  # degree
    }

    return processed_driver


def load_all_drivers(
    drivers_config: dict,
    frequency: np.ndarray,
    csv_settings: dict,
) -> list[dict[str, str | np.ndarray]]:

    processed_drivers = []
    for driver_name, driver_config in drivers_config.items():
        processed_drivers.append(
            load_driver_data(driver_name, driver_config, frequency, csv_settings),
        )

    return processed_drivers

# frequency                       NumPy array
# │
# processed_drivers               List
# ├── [0]                         Dictionary
# │   ├── name                    String
# │   ├── impedance               Complex NumPy array
# │   ├── acoustic_response       Complex NumPy array
# │   ├── impedance_magnitude     Float NumPy array (Ω)
# │   ├── impedance_phase         Float NumPy array (deg)
# │   ├── acoustic_magnitude      Float NumPy array (linear)
# │   └── acoustic_phase          Float NumPy array (deg)
# │
# ├── [1]                         Dictionary
# │   └── ...
# │
# └── [2]                         Dictionary
#     └── ...
