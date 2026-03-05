import csv


def read_sensor_data_for_city(file_path, city):
    """
    Reads pollutant values from CSV for a given city.
    Acts as the Sensor of the agent.
    """
    target = city.strip().lower()

    with open(file_path, mode="r") as file:
        reader = csv.DictReader(file)
        for row in reader:
            row_city = row.get("City", "").strip().lower()
            if row_city == target:
                return {
                    key: float(value)
                    for key, value in row.items()
                    if key != "City"
                }

    raise ValueError(f"City '{city}' not found in CSV.")
