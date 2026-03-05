from agent.rules import classify_pm25


class SimpleReflexAQIAgent:
    """
    Simple Reflex Agent:
    - Takes current percept only
    - Applies condition-action rules
    - No memory, no learning
    """

    def perceive_and_act(self, percept):
        """
        percept: dictionary containing pollutant values
        returns: AQI category
        """

        pm25_value = percept.get("PM2.5")

        category = classify_pm25(pm25_value)

        return category
