import os
import json
from dotenv import load_dotenv
from src.agent import initialize_agent

def main():
    load_dotenv()
    
    if not os.environ.get("GOOGLE_API_KEY"):
        print("Error: GOOGLE_API_KEY environment variable not set.")
        print("Please set it in your .env file or terminal before running.")
        return
    
    agent = initialize_agent()
    
    scenario = "You are approaching an intersection at 15 m/s. Analyze the scene and output a command."
    print(f"Scenario: {scenario}\n")
    
    try:
        response = agent.invoke({"messages": [("user", scenario)]})
        # If response_format is used, the final output might be in the response dictionary.
        # LangGraph typically returns the state. The final output is usually in `response["messages"][-1].content` or `response["structured_response"]` if response_format is set.
        # But wait, let's just print it to be safe.
        
        print("Decision JSON Output:")
        
        # When using response_format, the final structured Pydantic object is in 'structured_response'
        if "structured_response" in response:
            decision = response["structured_response"]
            # Print it as a nicely formatted JSON string
            print(decision.model_dump_json(indent=2))
        else:
            print("No structured response found. Raw output:")
            print(response["messages"][-1].content)
            
    except Exception as e:
        print(f"Error running agent: {e}")

if __name__ == "__main__":
    main()