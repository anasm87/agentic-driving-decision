import json
from langchain_core.tools import tool

@tool
def telemetry_tool() -> str:
    """Simulates the output of our C++ EKF and SLAM modules.
    Returns a JSON string containing current velocity, steering angle, and distance to the next waypoint.
    """
    return json.dumps({
        "velocity": 15.0,
        "steering_angle": 0.0,
        "distance_to_waypoint": 50.0
    })
