# Standard Library Import
import os
import json
from types import SimpleNamespace

# Third Part Import
from openai import OpenAI
from dotenv import load_dotenv

# Local Module Import
from tools import TOOLS,run_tool
from utilities.utilities import log


load_dotenv()
client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)


stream = client.chat.completions.create(
            model=os.getenv("MODEL"),
            messages=[{"role":"user", "content":"Tell me the weather of pune and weather pf delhi?"}],
            tools=TOOLS,
            stream=True
        )
full_response=""
calls={}  #index -> tool calls being builts
 
for chunk in stream:
    if not chunk.choices:
        continue
    delta = chunk.choices[0].delta
    for tc in (delta.tool_calls or []):
        obj = calls.setdefault(
            tc.index,
            SimpleNamespace(id=None, function=SimpleNamespace(name="", arguments="")),
        )
        if tc.id:
            obj.id=tc.id
        if tc.function and tc.function.name:
            obj.function.name += tc.function.name
        
        if tc.function and tc.function.arguments:
            obj.function.arguments += tc.function.arguments
            
calls_list = []
for key in sorted(calls):
    calls_list.append(calls[key])
    # if delta.tool_calls:
    #     print(delta.tool_calls, end="", flush=True)
        # full_response += piece
        

print(full_response)
