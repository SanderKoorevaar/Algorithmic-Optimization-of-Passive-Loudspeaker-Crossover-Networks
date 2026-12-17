def low_pass_1(frequency):

    return transfer

def low_pass_2(frequency, driver_impedance, components):

    return transfer, input_impedance

def low_pass_3(frequency, driver_impedance, components):

    return transfer, input_impedance

def band_pass_2(frequency, driver_impedance, components):

    return transfer, input_impedance

def band_pass_4(frequency, driver_impedance, components):

    return transfer, input_impedance

def high_pass_1(frequency, driver_impedance, components):

    return transfer, input_impedance

def high_pass_2(frequency, driver_impedance, components):

    return transfer, input_impedance

def high_pass_3(frequency, driver_impedance, components):

    return transfer, input_impedance

def series_notch(frequency, driver_impedance, components):

    return transfer, input_impedance

def shunt_notch(frequency, driver_impedance, components):

    return transfer, input_impedance

def low_shelf(frequency, driver_impedance, components):

    return transfer, input_impedance

def high_shelf(frequency, driver_impedance, components):

    return transfer, input_impedance

def l_pad(frequency, driver_impedance, components):

    return transfer, input_impedance

def zobel(frequency, driver_impedance, components):

    return transfer, input_impedance

def all_pass_2(frequency, driver_impedance, components):

    return transfer, input_impedance

TOPOLOGIES = {
    "low_pass_2": low_pass_2,
    "low_pass_3": low_pass_3,
    "band_pass_2": band_pass_2,
    "band_pass_4": band_pass_4,
    "high_pass_1": high_pass_1,
    "high_pass_2": high_pass_2,
    "high_pass_3": high_pass_3,
    "series_notch": series_notch,
    "shunt_notch": shunt_notch,
    "low_shelf": low_shelf,
    "high_shelf": high_shelf,
    "l_pad": l_pad,
    "zobel": zobel,
    "all_pass_2": all_pass_2
}

TOPOLOGY_COMPONENTS = {
    "low_pass_1": ("L1",),
    "low_pass_2": ("L1", "C1"),
    "low_pass_3": ("L1", "C1", "L2"),
    "high_pass_1": ("C1",),
    "high_pass_2": ("C1", "L1"),
    "high_pass_3": ("C1", "L1", "C2"),
    "l_pad": ("R1", "R2"),
    "zobel": ("R1", "C1")
}