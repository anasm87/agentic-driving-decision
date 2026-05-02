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
    
    # Let's mock the tool execution so we don't actually hit openai. Wait, the api_key is fake so it will fail on invoke.
    # I just want to check the structure of agent.invoke.
    try:
        agent.invoke({"messages": [("user", "Hello")]})
    except Exception as e:
        print("Exception:", e)

if __name__ == "__main__":
    test()