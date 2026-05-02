# Agentic AI Driving Decision Engine

An autonomous vehicle decision-making engine powered by LangChain and Google's Gemini LLMs. This engine uses a tool-calling architecture to gather real-time simulated telemetry and perception data, reason about the driving environment, and output rigid, structured control commands.

## Architecture

The system utilizes a **ReAct (Reasoning and Acting) loop** powered by LangChain's Agent graph architecture (`create_agent`). This architecture allows the LLM to iteratively reason about the driving environment and take actions (calling tools) to gather necessary data before arriving at a final decision.

### ReAct Loop & Tool Architecture

The decision-making process follows the ReAct pattern:

1.  **Reason (Thought):** The agent receives a driving scenario (e.g., "Approaching an intersection at 15 m/s") and determines what information is missing to make a safe decision.
2.  **Act (Tool Execution):** The agent calls specific tools to interact with the simulated vehicle environment:
    *   **`telemetry_tool`:** Simulates C++ EKF (Extended Kalman Filter) and SLAM modules. Returns vehicle kinematics such as velocity, steering angle, and distance to the next waypoint.
    *   **`perception_tool`:** Simulates a Vision-Language interface. It analyzes the scene to provide object bounding boxes and state descriptions (e.g., traffic light color, pedestrian status, obstacles).
3.  **Observe (Tool Output):** The agent receives the data from the tools and incorporates it into its reasoning context.
4.  **Final Decision:** Once sufficient information is gathered, the agent processes the consolidated context through its system prompt and produces a strictly formatted JSON output adhering to a Pydantic schema.

## Prerequisites

- Python 3.10+
- A Google API Key (GEMINI_API_KEY / GOOGLE_API_KEY) with access to Gemini 2.5 Flash.

## Installation

1. **Clone the repository and set up your virtual environment:**
```bash
python -m venv venv
# On Windows (Command Prompt):
.\venv\Scripts\activate
# On Windows (PowerShell):
.\venv\Scripts\Activate.ps1
# On macOS/Linux:
source venv/bin/activate
```

2. **Install dependencies:**
```bash
pip install -r requirements.txt
```

3. **Configure your API Key:**
Create a `.env` file in the root directory and add your Google API key:
```env
GOOGLE_API_KEY="AIzaSyYourActualKeyHere"
```
*(Alternatively, you can export it directly into your terminal session).*

## Usage

Run the main execution script to test the decision engine on an intersection scenario:

```bash
python main.py
```

### Expected Output

The engine strictly outputs a structured JSON response matching the Pydantic schema:

```json
Scenario: You are approaching an intersection at 15 m/s. Analyze the scene and output a command.

Decision JSON Output:
{
  "chain_of_thought": "Approaching an intersection at 15 m/s. Telemetry indicates 50m to waypoint. Perception shows a RED traffic light and a pedestrian crossing. To ensure safety and obey traffic laws, the vehicle must brake.",
  "command": "BRAKE",
  "confidence": 1.0
}
```

## Testing

A suite of unit tests is provided to ensure tool reliability and agent schema compliance without requiring external API calls (API calls are mocked using `unittest.mock`).

To run the tests:
```bash
python -m pytest tests/test_decision.py
```

## Project Structure

```
├── main.py                     # Entry point and scenario execution
├── requirements.txt            # Project dependencies
├── .env                        # (Create this) Environment variables
├── src/
│   ├── agent.py                # LangChain tool-calling agent definition & schema
│   └── tools/
│       ├── perception_tool.py  # Mock Vision-Language perception interface
│       └── telemetry_tool.py   # Mock SLAM & EKF telemetry interface
└── tests/
    └── test_decision.py        # Pytest suite with mocked LLM responses