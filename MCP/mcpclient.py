from langchain_mcp_adapters.client import MultiServerMCPClient
from langgraph.prebuilt import create_react_agent
from langchain_groq import ChatGroq
import os
import asyncio
from dotenv import load_dotenv

load_dotenv()

async def main():
    client = MultiServerMCPClient(
        {
            "math": {                                ## Tool 1 - Math Tool
                "command":"python",
                "args":["MCP/mathserver.py"],            ### giving the absolute path to our server
                "transport":"stdio"                  ### runs in commandline
            },
            "weather":{
                "url":"http://localhost:8000/mcp",   ## make sure that the server is running here
                "transport":"streamable_http"
            }
        }
    )

    os.environ["GROQ_API_KEY"] = os.getenv("GROQ_API_KEY")

    tools = await client.get_tools()
    model = ChatGroq(model = "qwen/qwen3.8-27b")
    agent = create_react_agent(model, tools)

    math_response = await agent.ainvoke(
        {"messages":[{"role":"user","content":"What's (3+5) * 10? Also list me down the steps"}]}
    )
    print("Math response: ", math_response["messages"][-1].content)

    weather_response = await agent.ainvoke(
        {"messages":[{"role":"user","content":"What is the weather like in Delhi?"}]}
    )
    print("Weather response: ", weather_response["messages"][-1].content)

asyncio.run(main())


