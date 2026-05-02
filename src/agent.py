from pydantic import BaseModel, Field
from langchain_core.messages import HumanMessage
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.agents import create_agent
from src.tools.telemetry_tool import telemetry_tool
from src.tools.perception_tool import perception_tool

class DecisionOutput(BaseModel):
    chain_of_thought: str = Field(description="Step-by-step reasoning for the decision")
    command: str = Field(description="Command to execute: BRAKE, ACCELERATE, or STEER")
    confidence: float = Field(description="Confidence level of the decision from 0.0 to 1.0")

def initialize_agent():
    # Using the exact working model you specified
    llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0)
    tools = [telemetry_tool, perception_tool]
    
    system_prompt = """You are strictly an Autonomous Vehicle Decision Engine.
Your task is to analyze the scene, query your tools for telemetry and perception data, and then output a final decision.
You must output your final decision using the provided response schema.
"""

    # create_agent is standard in LangChain >= 0.3.0
    agent = create_agent(
        model=llm,
        tools=tools,
        system_prompt=system_prompt,
        response_format=DecisionOutput
    )
    return agent
