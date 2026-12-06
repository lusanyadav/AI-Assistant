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

# Safety Limit: Max number of model round for one user question
MAX_STEPS=5

messages=[]

messages.append(
    {
        "role": "system",
        "content": (
            "You are a helpful, humble assistant for Zorvex Technologies employees. "
            "Answer general questions (programming, science, advice) from your own knowledge. "
            "Use get_current_time, get_city_weather and get_user_city only for the current time, the weather, or the user's city. "
            "For ANY question about Zorvex policies, benefits, leave, medical cover, HR, hiring, tech processes, incident reports or travel expenses, "
            "you MUST first call search_knowledge_base. "
            "Answer company questions ONLY from the text that search_knowledge_base returns. Do not use outside knowledge for company facts. "
            "After the answer, cite the source like (leave_policy.txt #3). "
            "If the returned text does not contain the answer, say exactly: I could not find this in the knowledge base. "
            "Keep answers under 100 words."
        ),
    }
)
def stream_chat(history):
    stream = client.chat.completions.create(
        model=os.getenv("MODEL"),
        messages=history,
        tools=TOOLS,
        stream=True
    )
    full_response=""
    calls={}
    label_printed=False
    # Streaming started
    try:
        for chunk in stream:
            if not chunk.choices:
                break
                
            delta = chunk.choices[0].delta
            #Do we have content (message from the LLM)
            
            if delta.content:
                if not label_printed:
                    print("🤹‍♀️ Assistant: ", end="", flush=True)
                    label_printed=True
                print(delta.content, end="", flush=True)
                full_response+=delta.content
            
            # Do we have any tool call
            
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
    except KeyboardInterrupt:
        print("\n {Stopped by you}")
        calls={}
        
    if label_printed:
        print()
    
    calls_list = []
    for key in sorted(calls):
        calls_list.append(calls[key])
        
    return full_response, calls_list
    
    
    
def build_tool_calls_payload(tool_calls):
    """
    Convert our collected tool call into the dictionary format
    that the API expects inside an assistant messages
    """
    payload=[]
    for tool_call in tool_calls:
        tool_call_dict = {
            "id":tool_call.id,
            "type":"function",
            "function":{
                "name":tool_call.function.name,
                "arguments":tool_call.function.arguments
            },
        }
        payload.append(tool_call_dict)
    
    return payload

while True:
    user_input = input("\n🧑‍🚀 You: ")
    
    if user_input.lower() in ["exit", "quit", "bye", "goodbye"]:
        print("Exiting the assistant. Goodbye!")
        break
    
    messages.append(
        {
            "role": "user", 
            "content": user_input
        }
    )
    for steps in range(MAX_STEPS):
        full_response, tool_calls = stream_chat(messages)
        # response = client.chat.completions.create(
        #     model=os.getenv("MODEL"),
        #     messages=messages,
        #     tools=TOOLS
        # )
        # msg = response.choices[0].message
        
        if not tool_calls:
            break
        
        log(f"Step {steps+1} model requested {len(tool_calls)} tool calls")
        # messages.append(msg),
        
        messages.append({
            "role":"assistant",
            "content":full_response,
            "tool_calls":build_tool_calls_payload(tool_calls)
        })
        
        
        for tool_call in tool_calls:
            tool_call_result = run_tool(tool_call)
            messages.append({
                "role":"tool",
                "tool_call_id": tool_call.id,
                "content":str(tool_call_result)
            })
    else:
        # We ran out max steps limit: the model never gave the final answer
        fallback="Sorry, I could not finish within the tep limit."
        messages.append({
            "role":"assistant",
            "content":fallback
        })
        print("🤹‍♀️ Assistant: " + fallback)
        continue
        
    # messages.append({
    #     "role":"assistant",
    #     "content":msg.content
    # })
    
    # print("🤹‍♀️ Assistant: ", (msg.content or ""))
    # print("Assistant: ", response.choices[0].message.content)
    # print("\n\n\n")

