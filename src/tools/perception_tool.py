from langchain_core.tools import tool

@tool
def perception_tool(scenario: str) -> str:
    """A mock Vision-Language interface.
    Takes a scenario string and returns a bounding box/state description.
    """
    scenario_lower = scenario.lower()
    if "intersection" in scenario_lower:
        return "Traffic light: RED. Pedestrian: CROSSING. Bounding box: [100, 200, 300, 400]."
    elif "highway" in scenario_lower:
        return "Traffic clear. Lane lines: VISIBLE."
    return "Unknown scenario. No specific perception available."
