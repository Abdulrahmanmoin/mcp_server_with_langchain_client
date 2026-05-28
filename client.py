import os
import asyncio
from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain.agents import create_agent
from langchain_groq import ChatGroq

from dotenv import load_dotenv
load_dotenv()


async def main():
    client=MultiServerMCPClient(
            {
                "maths": {
                    "command":"python",
                    "args":["mathserver.py"],
                    "transport":"stdio",
                },
                "weather": {
                    "url": "http://localhost:8000/mcp",
                    "transport":"streamable-http",
                }
            }
    )

    tools=await client.get_tools()

    model=ChatGroq(model="qwen/qwen3-32b")

    agent=create_agent(model,tools)

    math_response=await agent.ainvoke({"messages":[{"role":"user","content":"What is (2*4)+6?"}]})

    print("Math response: ", math_response["messages"][-1].content)

    weather_response=await agent.ainvoke({"messages":[{"role":"user","content":"What is the weather like in New York?"}]})

    print("Weather response: ", weather_response["messages"][-1].content)

asyncio.run(main())