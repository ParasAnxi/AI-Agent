from langchain_core.messages import HumanMessage
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.tools import tool
from langgraph.prebuilt import create_react_agent
from dotenv import load_dotenv
from calculator import sum, multiply, division, sub

load_dotenv()

@tool
def calculator(a: float, b: float) -> str:
    """Useful for performic basic arithmetic calculation"""
    print("tool called")
    return f"The sum of {a} and {b} is {a + b}"


def main():
    model = ChatGoogleGenerativeAI(model="gemini-1.5-flash", temperature=0)
    tools = [sum, sub, multiply, division]
    agent_executor = create_react_agent(model, tools)
    print("Welcome")
    while True:
        user_input = input("\nYou: ").strip()
        if user_input.lower() in {"quit", "exit"}:
            break
        print("\nAgent: ", end="")
        for chunk in agent_executor.stream({"messages": [HumanMessage(content=user_input)]}):
            for event in chunk.values():
                for message in event.get("messages", []):
                    print(message.content, end="")
        print()


if __name__ == "__main__":
    main()
