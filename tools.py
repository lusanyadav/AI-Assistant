from datetime import datetime
import requests
import json
from utilities.utilities import log
from rag import search


def get_current_time():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

def get_city_weather(city):
    url = f"https://wttr.in/{city}?format=3"
    response = requests.get(url, timeout=10)
    # This will raise HTTP Error if something goes well
    response.raise_for_status()
    return response.text

def get_user_city():
    return "Banglore"

def search_knowledge_base(query):
    # search(query)
    results=search(query, top_k=3)
    log(f"📚 Knowledge base search: {query}")
    for r in results:
        log(f" {r['score']:.2f} - {r['source']} #{r['chunk_id']}")
        
    blocks=[]
    for r in results:
        sourceFileName = r['source']
        chunkId        = r['chunk_id']
        chunkText      = r['text']
        
        header = f"[{sourceFileName} #{chunkId}]"
        block = f"{header}\n{chunkText}"
        blocks.append(block)
    
    return "\n\n".join(blocks)
        



TOOLS=[
    {
        "type":"function",
        "function":{
            "name":"get_current_time",
            "description":"Helps to get the current date and time.",
            "parameters":{
                "type":"object",
                "properties":{}
            }
        }
    },
    {
        "type":"function",
        "function":{
            "name":"get_city_weather",
            "description":"Helps to return the live or current weather or any city.",
            "parameters":{
                "type":"object",
                "properties":{
                    "city":{
                        "type":"string",
                        "description":"store the name of city of which the current or live weather is required."
                    }
                },
                "required":["city"]
            }
        }
    },
    {
        "type":"function",
        "function":{
            "name":"get_user_city",
            "description":"Helps to get the city of the user. use this when the user says my city, my location, my home, or without naming the city etc",
            "parameters":{
                "type":"object",
                "properties":{}
            }
        }
    },
    {
        "type":"function",
        "function":{
            "name":"search_knowledge_base",
            "description":"Searche the company knowledge base: leave, medical, Hr, Hiring, Tech, incident, reports and travel expense policies. Use it for any questions related to company policies and documents. Returns the most revelevant passages with their source.",
            "parameters":{
                "type":"object",
                "properties":{
                    "query":{
                        "type":"string",
                        "description":"The user's questions, rewritten as a short, self-contained search query."
                    }
                }
            },
            "required":["query"]
        }
    }
]

FUNCTION_NAME_TO_FUNCTION_MAP = {
    "get_current_time":get_current_time,
    "get_city_weather":get_city_weather,
    "get_user_city":get_user_city,
    "search_knowledge_base":search_knowledge_base
}


def run_tool(tool_call):
    function_name = tool_call.function.name
    function_arguments={}
    try:
        function_arguments = json.loads(tool_call.function.arguments or "{}")
        log(f"🛠️ {function_name}({function_arguments})")
        function_to_call = FUNCTION_NAME_TO_FUNCTION_MAP[function_name]
        function_result = function_to_call(**function_arguments)
    except Exception as e:
        function_result = f"Error while running {function_to_call} : {e}"
    
    log(f"   →🇧 {function_result}")
    return str(function_result)