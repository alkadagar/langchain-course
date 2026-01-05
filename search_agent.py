import os
from dotenv import load_dotenv
load_dotenv()

from langchain.agents import create_agent
from langchain_core.tools import tool
from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI
from langchain_tavily import TavilySearch


llm = ChatOpenAI(model="gpt-5")
tools = [TavilySearch()]


agent = create_agent(model=llm, tools=tools)



def main():
    TAVILY_API_KEY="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"

    print("Hello from langchain-course!")
    result = agent.invoke({"messages": HumanMessage(content="Search job openings in Google on linkedin where the location is Gurgaon, India")})
    print(result)

if __name__ == "__main__":
    main()