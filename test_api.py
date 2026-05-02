import json
from langchain_openai import ChatOpenAI
from langchain.agents import create_agent
from src.tools.telemetry_tool import telemetry_tool
from src.tools.perception_tool import perception_tool

def test():
    llm = ChatOpenAI(model="gpt-4o", temperature=0, api_key="sk-test")
    tools = [telemetry_tool, perception_tool]
    
    agent = create_agent(
        model=llm,
        tools=tools,
        system_prompt="You are an autonomous vehicle decision engine."
    )
    print("Agent created:", agent)
    print("Available methods:", dir(agent))

if __name__ == "__main__":
    test()