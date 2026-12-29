import os
from dotenv import load_dotenv
from langchain.agents import create_agent
from Tools import get_logs
from langchain_core.tools import tool
from Weavite_Connection import response
from Prompts import test_prompt

load_dotenv()
# api_key = os.getenv("GEMINI_API_KEY",default=None)

@tool
def search_vector_database(query:str) -> str:
    '''
    Search the vector database for relevant chunks
    '''
    if not response.objects:
        return "No matching records found."
    return "\n".join(str(obj.properties) for obj in response.objects)


agent = create_agent(
    model = "google_genai:gemini-3.5-flash-lite",
    # system_prompt = prompt,
    tools = [get_logs,search_vector_database]
)

agent_output = agent.invoke(
    {"messages": [{"role":"user","content": test_prompt}]}
)

print(agent_output["messages"][-1].content_blocks)
