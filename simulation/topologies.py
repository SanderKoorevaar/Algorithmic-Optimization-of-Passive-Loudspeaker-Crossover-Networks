import numpy as np

type TopologyResult = tuple[np.ndarray, np.ndarray]
type Components = tuple[float, ...]


def parallel(*impedance):
    admittance = 0
    for impedance in impedance:
        admittance += 1 / impedance
    return 1 / admittance


def low_pass_1(
    omega: np.ndarray,
    load_impedance: np.ndarray,
    components: Components,
) -> TopologyResult:
    L, = components

    input_impedance = load_impedance + 1j * omega * L
    transfer = load_impedance / input_impedance

    return transfer, input_impedance


def low_pass_2(
    omega: np.ndarray,
    load_impedance: np.ndarray,
    components: Components,
) -> TopologyResult:
    return transfer, input_impedance


def low_pass_3(
    omega: np.ndarray,
    load_impedance: np.ndarray,
    components: Components,
) -> TopologyResult:
    return transfer, input_impedance


def band_pass_2(
    omega: np.ndarray,
    load_impedance: np.ndarray,
    components: Components,
) -> TopologyResult:
    L, C = components

    input_impedance = load_impedance + 1 / (1j * omega * C) + 1j * omega * L
    sZC = 1j * omega * load_impedance * C
    transfer = load_impedance / input_impedance

    return transfer, input_impedance


def band_pass_4(
    omega: np.ndarray,
    load_impedance: np.ndarray,
    components: Components,
) -> TopologyResult:
    return transfer, input_impedance


def high_pass_1(
    omega: np.ndarray,
    load_impedance: np.ndarray,
    components: Components,
) -> TopologyResult:
    C, = components

    input_impedance = load_impedance + 1 / (1j * omega * C)
    sZC = 1j * omega * load_impedance * C
    transfer = sZC / (sZC + 1)

    return transfer, input_impedance


def high_pass_2(
    omega: np.ndarray,
    load_impedance: np.ndarray,
    components: Components,
) -> TopologyResult:
    return transfer, input_impedance


def high_pass_3(
    omega: np.ndarray,
    load_impedance: np.ndarray,
    components: Components,
) -> TopologyResult:
    return transfer, input_impedance


def series_notch(
    omega: np.ndarray,
    load_impedance: np.ndarray,
    components: Components,
) -> TopologyResult:
    return transfer, input_impedance


def shunt_notch(
    omega: np.ndarray,
    load_impedance: np.ndarray,
    components: Components,
) -> TopologyResult:
    return transfer, input_impedance


def low_shelf(
    omega: np.ndarray,
    load_impedance: np.ndarray,
    components: Components,
) -> TopologyResult:
    return transfer, input_impedance


def high_shelf(
    omega: np.ndarray,
    load_impedance: np.ndarray,
    components: Components,
) -> TopologyResult:
    return transfer, input_impedance


def l_pad(
    omega: np.ndarray,
    load_impedance: np.ndarray,
    components: Components,
) -> TopologyResult:
    return transfer, input_impedance


def zobel(
    omega: np.ndarray,
    load_impedance: np.ndarray,
    components: Components,
) -> TopologyResult:
    return transfer, input_impedance


def all_pass_2(
    omega: np.ndarray,
    load_impedance: np.ndarray,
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
    },
    "low_pass_3": {
        "function": low_pass_3,
    },
    "band_pass_2": {
        "function": band_pass_2,
        "components": ("L1", "C1"),
    },
    "band_pass_4": {
        "function": band_pass_4,
    },
    "high_pass_1": {
        "function": high_pass_1,
        "components": ("C1",),
    },
    "high_pass_2": {
        "function": high_pass_2,
    },
    "high_pass_3": {
        "function": high_pass_3,
    },
    "series_notch": {
        "function": series_notch,
    },
    "shunt_notch": {
        "function": shunt_notch,
    },
    "low_shelf": {
        "function": low_shelf,
    },
    "high_shelf": {
        "function": high_shelf,
    },
    "l_pad": {
        "function": l_pad,
    },
    "zobel": {
        "function": zobel,
    },
}
