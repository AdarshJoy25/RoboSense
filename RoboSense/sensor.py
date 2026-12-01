import random


def read_temperature():
    """Return a simulated temperature in degrees Celsius."""
    return round(random.uniform(20, 40), 2)


def read_humidity():
    """Return a simulated relative humidity percentage."""
    return round(random.uniform(30, 90), 2)


def read_distance():
    """Return a simulated ultrasonic distance in centimetres."""
    return round(random.uniform(5, 200), 2)


def get_sensor_data():
    """Collect all simulated sensor readings in one dictionary."""
    return {
        "temperature": read_temperature(),
        "humidity": read_humidity(),
        "distance": read_distance(),
    }
