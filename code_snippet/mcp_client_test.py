import asyncio
from pathlib import Path
import os
import sys
from fastmcp import Client
from fastmcp.client.transports import PythonStdioTransport

# SERVER_PATH="mcp_servers/weather_server.py"

# SAMPLE_INPUT={"get_city_weather":{"city":"Mumbai"}}

SERVER_PATH="mcp_servers/knowledge_base/knowledge_base_server.py"

SAMPLE_INPUT={"search_knowledge_base":{"query":"How many days are given for maternity leaves in our organization."}}

transport = PythonStdioTransport(
        SERVER_PATH,
        python_cmd=sys.executable,
        env=dict(os.environ),
    )

def result_to_text(result):
    parts=[]
    for item in result.content:
        if item.type == "text":
            parts.append(item.text)
    
    return "\n".join(parts).strip()
    
async def main():
    async with Client(transport) as client:
        tools = await client.list_tools()
        print(f"{SERVER_PATH} has {len(tools)} tools \n")
        
        for tool in tools:
            print("Tool         :", tool.name)
            print("Description  :", tool.description)
            print("Inputs       :", tool.input_schema)
            
            result = await client.call_tool(tool.name, SAMPLE_INPUT.get(tool.name, {}))
            
            print("Result       :", result_to_text(result))
            print("\n")
            

asyncio.run(main())