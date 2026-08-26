from dotenv import load_dotenv

load_dotenv()
from langchain.agents import create_agent
from langchain.tools import tool
from langchain_core.messages import HumanMessage
from langchain_ollama import ChatOllama


@tool
def search(query: str) -> str:
    """tool that seaarches over internet
    Args
        query: the query to search for
    Returns:
        str: the search result
    """
    
    print(f"Searching for : {query}")
    return "tokyo weather is sunny and the temperature is 20 degrees"

llm = ChatOllama(model="llama3.2")
tools = [search]
agent = create_agent(
    model=llm,
    tools=tools
)


def main():
    print(" Hello from langchain_course")

    result = agent.invoke({"messages": HumanMessage(content="What is the weather in tokyo?")})
    print(result)

if __name__ == "__main__":
    main()


