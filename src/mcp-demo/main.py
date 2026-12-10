from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain.agents import create_agent
from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
import asyncio

load_dotenv()


CHAT_MODEL = "google_genai:gemini-3.5-flash-lite"


async def main() -> None:
    client = MultiServerMCPClient(
        {
            "math": {
                "command": "python",
                "args": ["math-server.py"],
                "transport": "stdio",
            },
            "weather": {
                "url": "http://localhost:8000/mcp",
                "transport": "streamable-http",
            },
        }
    )
    tools = await client.get_tools()
    model = init_chat_model(model=CHAT_MODEL)
    agent = create_agent(model, tools)
    response = await agent.ainvoke({"messages":"What is the weather in Tokyo? and what is 2+2*3"})
    print(response["messages"][-1].text)


asyncio.run(main())
