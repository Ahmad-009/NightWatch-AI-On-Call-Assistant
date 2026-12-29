from langchain.agents import create_agent
from Prompts import app_agent_prompt
# from file_names import paths
from Tools import get_files_names

app_agent = create_agent(
    model="google_genai:gemini-3.5-flash-lite",
    system_prompt=[app_agent_prompt],
    tools = [get_files_names]
)

app_agent_response = app_agent.invoke(
    {"messages": [{"role":"user","content": app_agent_prompt}]}
)

print(app_agent_response["messages"][-1].content_blocks)