from environment.sensor_reader import read_sensor_data_for_city
from agent.reflex_agent import SimpleReflexAQIAgent


def main():
    print("------ AQI SIMPLE REFLEX AGENT ------\n")

    city = input("Enter city: ").strip()
    if not city:
        print("City is required.")
        return

    try:
        # Sensor input (Environment)
        percept = read_sensor_data_for_city("data/sample_data.csv", city)
    except ValueError as exc:
        print(exc)
        return

    print("Sensor Data:", percept)

    # Agent
    agent = SimpleReflexAQIAgent()

    # Action
    result = agent.perceive_and_act(percept)

    print("\nAQI Category:", result)
    print("\n-------------------------------------")


if __name__ == "__main__":
    main()
