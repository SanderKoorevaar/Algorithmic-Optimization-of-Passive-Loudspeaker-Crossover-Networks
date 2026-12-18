import numpy as np

type TopologyResult = tuple[np.ndarray, np.ndarray]
type Components = tuple[float, ...]


def low_pass_1(
    frequency: np.ndarray,
    driver_impedance: np.ndarray,
    components: Components,
) -> TopologyResult:
    return transfer, input_impedance


def low_pass_2(
    frequency: np.ndarray,
    driver_impedance: np.ndarray,
    components: Components,
) -> TopologyResult:
    return transfer, input_impedance


def low_pass_3(
    frequency: np.ndarray,
    driver_impedance: np.ndarray,
    components: Components,
) -> TopologyResult:
    return transfer, input_impedance


def band_pass_2(
    frequency: np.ndarray,
    driver_impedance: np.ndarray,
    components: Components,
) -> TopologyResult:
    return transfer, input_impedance


def band_pass_4(
    frequency: np.ndarray,
    driver_impedance: np.ndarray,
    components: Components,
) -> TopologyResult:
    return transfer, input_impedance


def high_pass_1(
    frequency: np.ndarray,
    driver_impedance: np.ndarray,
    components: Components,
) -> TopologyResult:
    return transfer, input_impedance


def high_pass_2(
    frequency: np.ndarray,
    driver_impedance: np.ndarray,
    components: Components,
) -> TopologyResult:
    return transfer, input_impedance


def high_pass_3(
    frequency: np.ndarray,
    driver_impedance: np.ndarray,
    components: Components,
) -> TopologyResult:
    return transfer, input_impedance


def series_notch(
    frequency: np.ndarray,
    driver_impedance: np.ndarray,
    components: Components,
) -> TopologyResult:
    return transfer, input_impedance


def shunt_notch(
    frequency: np.ndarray,
    driver_impedance: np.ndarray,
    components: Components,
) -> TopologyResult:
    return transfer, input_impedance


def low_shelf(
    frequency: np.ndarray,
    driver_impedance: np.ndarray,
    components: Components,
) -> TopologyResult:
    return transfer, input_impedance


def high_shelf(
    frequency: np.ndarray,
    driver_impedance: np.ndarray,
    components: Components,
) -> TopologyResult:
    return transfer, input_impedance


def l_pad(
    frequency: np.ndarray,
    driver_impedance: np.ndarray,
    components: Components,
) -> TopologyResult:
    return transfer, input_impedance


def zobel(
    frequency: np.ndarray,
    driver_impedance: np.ndarray,
    components: Components,
) -> TopologyResult:
    return transfer, input_impedance


def all_pass_2(
    frequency: np.ndarray,
    driver_impedance: np.ndarray,
    components: Components,
) -> TopologyResult:
    return transfer, input_impedance


TOPOLOGIES = {
    "low_pass_1": {
        "function": low_pass_1,
        "components": ("L1",),
    },
    "low_pass_2": {
        "function": low_pass_2,
        "components": ("L1", "C1"),
    }
    "low_pass_3": {
        "function": low_pass_3,
    }
    "band_pass_2": {
        "function": band_pass_2,
    }
    "band_pass_4": {
        "function": band_pass_4,
    }
    "high_pass_1": {
        "function": high_pass_1,
    }
    "high_pass_2": {
        "function": high_pass_2,
    }
    "high_pass_3": {
        "function": high_pass_3,
    }
    "series_notch": {
        "function": series_notch,
    }
    "shunt_notch": {
        "function": shunt_notch,
    }
    "low_shelf": {
        "function": low_shelf,
    }
    "high_shelf": {
        "function": high_shelf,
    }
    "l_pad": {
        "function": l_pad,
    }
    "zobel": {
        "function": zobel,
    },
}
