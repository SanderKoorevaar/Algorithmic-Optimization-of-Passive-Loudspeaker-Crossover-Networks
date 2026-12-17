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
    "low_pass_1": {
        "function": low_pass_1,
        "components": ("L1",)
    },
    "low_pass_2": {
        "function": low_pass_2,
        "components": ("L1", "C1")
    }
}