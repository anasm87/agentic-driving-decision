import pytest
from unittest.mock import patch, MagicMock
import json
from src.agent import initialize_agent
from src.tools.telemetry_tool import telemetry_tool
from src.tools.perception_tool import perception_tool

def test_telemetry_tool():
    """Test that the telemetry tool returns the expected JSON structure."""
    result = telemetry_tool.invoke({})
    data = json.loads(result)
    assert "velocity" in data
    assert "steering_angle" in data
    assert "distance_to_waypoint" in data
    assert data["velocity"] == 15.0

def test_perception_tool():
    """Test that the perception tool returns appropriate mocked descriptions based on keywords."""
    result_intersection = perception_tool.invoke({"scenario": "Approaching an intersection"})
    assert "RED" in result_intersection
    assert "CROSSING" in result_intersection

    result_highway = perception_tool.invoke({"scenario": "Driving on a highway"})
    assert "Traffic clear" in result_highway

@patch("src.agent.ChatGoogleGenerativeAI")
def test_agent_decision_format(MockChatGoogleGenerativeAI):
    """Test the agent's initialization."""
    # We mock the ChatGoogleGenerativeAI to avoid making real API calls during unit tests
    mock_llm_instance = MagicMock()
    MockChatGoogleGenerativeAI.return_value = mock_llm_instance
    
    agent = initialize_agent()
    
    assert agent is not None
    # We can check that the graph is compiled by checking its attributes
    assert hasattr(agent, "invoke")
