import os
from langchain_core.messages import HumanMessage
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.tools import tool
from langgraph.prebuilt import create_react_agent
from langchain.agents import create_agent
from dotenv import load_dotenv

load_dotenv()

@tool
def calculator(a: float,b:float) -> str:
    """useful for performing bascic calculations using 2 numbers"""
    print("tool called")
    return f"the sum of {a} and {b} is {a+b}"


def main():
    api_key = os.environ.get("GEMINI_API_KEY")
    model = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash",
        google_api_key=api_key,
        temperature=0.0
    )

    tools=[calculator]
    agent_excutor=create_agent(model,tools)
    print("Welcome! I'm your AI assistant. Type 'quit' to exit.")
    print("You can ask me to perform calculations or chat with me.")

    while True:
        user_input=input("\nYou: ").strip()

        if user_input == "quit":
            break
        
        print("\nAssistant: ",end="")
        for chunk in agent_excutor.stream(
            {"messages": [HumanMessage(content=user_input)]}
        ):
            if "agent" in chunk and "messages" in chunk["agent"]:
                for message in chunk["agent"]["messages"]:
                    print(message.content,end="")
            print()





    
   

    


if __name__ == "__main__":
    main()
